--!strict
-- Garis waktu adegan aksi: kejadian, kamera, getaran, hitstop, dan pembatalan. ModuleScript untuk client.
--
-- local Adegan = require(path.AdeganSinematik)
-- local a = Adegan.mulai({
--     lama = 3,
--     pusat = karakter.HumanoidRootPart, -- kamera mengikuti bagian ini
--     -- detik, jarak, ketinggian (derajat), putaran (derajat), tinggi sasaran, miring (derajat), FOV
--     kamera = { { 0, 6, 5, 180, 1.5, -12, 55 }, { 0.6, 14, 20, 140, 1, 0, 80 }, { 3, 12, 15, 150, 1, 0, 70 } },
--     kejadian = {
--         { 0.5, function(a) a:guncang(1); a:hentikan(0.1) end },
--     },
--     jalan = function(t) end, -- tiap bingkai
--     laju = function(k) track:AdjustSpeed(k) end, -- animasi ikut hitstop
--     selesai = function(dibatalkan) end, -- kembalikan cahaya, musik, dan kendali di sini
-- })
-- a:batal() -- saat karakter mati atau skill dipotong
local RunService = game:GetService("RunService")

export type Opsi = {
	lama: number,
	pusat: BasePart?,
	kamera: { { number } }?,
	kejadian: { { any } }?,
	jalan: ((number) -> ())?,
	laju: ((number) -> ())?,
	selesai: ((boolean) -> ())?,
}

local M = {}
local Kelas = {}
Kelas.__index = Kelas
local aktif: any = nil

-- Hermite monoton: kecepatan tersambung antar titik kunci dan tidak pernah melewati nilainya.
function M.halus(kunci: { { number } }, kolom: number, t: number): number
	local n = #kunci
	if t <= kunci[1][1] then
		return kunci[1][kolom]
	elseif t >= kunci[n][1] then
		return kunci[n][kolom]
	end
	local i = 1
	while kunci[i + 1][1] <= t do
		i += 1
	end
	local function miring(j: number): number
		if j == 1 or j == n then
			return 0
		end
		local a = (kunci[j][kolom] - kunci[j - 1][kolom]) / (kunci[j][1] - kunci[j - 1][1])
		local b = (kunci[j + 1][kolom] - kunci[j][kolom]) / (kunci[j + 1][1] - kunci[j][1])
		return if a * b <= 0 then 0 else 2 * a * b / (a + b)
	end
	local h = kunci[i + 1][1] - kunci[i][1]
	local u = (t - kunci[i][1]) / h
	local u2, u3 = u * u, u * u * u
	return (2 * u3 - 3 * u2 + 1) * kunci[i][kolom]
		+ (u3 - 2 * u2 + u) * h * miring(i)
		+ (3 * u2 - 2 * u3) * kunci[i + 1][kolom]
		+ (u3 - u2) * h * miring(i + 1)
end

-- Hentakan kamera. kuat: 0,3 pukulan biasa, 1 hantaman besar.
function Kelas.guncang(self: any, kuat: number)
	self.pegasV += Vector3.new(math.random() * 0.9 - 0.45, -1, 0.35) * kuat * 5
	self.putarV += Vector3.new(-1, math.random() * 0.7 - 0.35, math.random() * 1.8 - 0.9) * kuat * 17
	self.derau = math.max(self.derau, kuat)
end

-- Hitstop: waktu adegan melambat selama beberapa ratus milidetik; getaran tetap berjalan.
function Kelas.hentikan(self: any, lama: number, laju: number?)
	self.sisaHenti, self.kecepatan = lama, laju or 0.05
	if self.opsi.laju then
		self.opsi.laju(self.kecepatan)
	end
end

local function akhiri(self: any, dibatalkan: boolean)
	if self.usai then
		return
	end
	self.usai = true
	RunService:UnbindFromRenderStep("AdeganSinematik")
	if aktif == self then
		aktif = nil
	end
	local cam = workspace.CurrentCamera
	if self.opsi.kamera and cam then
		cam.CameraType, cam.FieldOfView = self.tipeAsal, self.fovAsal
	end
	if self.opsi.laju and self.kecepatan ~= 1 then
		self.opsi.laju(1)
	end
	if self.opsi.selesai then
		self.opsi.selesai(dibatalkan)
	end
end

function Kelas.batal(self: any)
	akhiri(self, true)
end

function M.mulai(opsi: Opsi): any
	if aktif then
		aktif:batal()
	end
	local cam = workspace.CurrentCamera
	local kejadian = table.clone(opsi.kejadian or {})
	table.sort(kejadian, function(a, b)
		return a[1] < b[1]
	end)
	local self: any = setmetatable({
		opsi = opsi, t = 0, berikut = 1, usai = false, sisaHenti = 0, kecepatan = 1,
		pegas = Vector3.zero, pegasV = Vector3.zero, putar = Vector3.zero, putarV = Vector3.zero, derau = 0, jam = 0,
		tipeAsal = cam.CameraType, fovAsal = cam.FieldOfView,
	}, Kelas)
	aktif = self
	-- putaran kamera dihitung dari arah hadap saat adegan mulai, supaya kamera tidak ikut berputar bersama badan
	local arahAwal = 0
	if opsi.pusat then
		local v = opsi.pusat.CFrame.LookVector
		arahAwal = math.atan2(-v.X, -v.Z)
	end
	local saring = RaycastParams.new()
	saring.FilterType = Enum.RaycastFilterType.Exclude
	if opsi.pusat and opsi.pusat.Parent then
		saring.FilterDescendantsInstances = { opsi.pusat.Parent }
	end
	if opsi.kamera then
		cam.CameraType = Enum.CameraType.Scriptable
	end

	RunService:BindToRenderStep("AdeganSinematik", Enum.RenderPriority.Camera.Value + 5, function(dt: number)
		dt = math.min(dt, 0.1)
		if opsi.pusat and not opsi.pusat:IsDescendantOf(workspace) then
			self:batal()
			return
		end
		if self.sisaHenti > 0 then
			self.sisaHenti -= dt
			if self.sisaHenti <= 0 then
				self.kecepatan = 1
				if opsi.laju then
					opsi.laju(1)
				end
			end
		end
		self.t += dt * self.kecepatan
		while not self.usai and self.berikut <= #kejadian and kejadian[self.berikut][1] <= self.t do
			self.berikut += 1
			kejadian[self.berikut - 1][2](self)
		end
		if not self.usai and opsi.jalan then
			opsi.jalan(self.t)
		end
		if self.usai then -- dibatalkan dari dalam kejadian
			return
		end

		if opsi.kamera and opsi.pusat then
			local k, t = opsi.kamera, self.t
			local sasaran = opsi.pusat.Position + Vector3.yAxis * M.halus(k, 5, t)
			local arah = CFrame.Angles(0, arahAwal + math.rad(M.halus(k, 4, t)), 0) * CFrame.Angles(-math.rad(M.halus(k, 3, t)), 0, 0)
			local jarak = M.halus(k, 2, t)
			local halang = workspace:Raycast(sasaran, arah.LookVector * -(jarak + 1), saring)
			if halang then
				jarak = math.max(2, halang.Distance - 1)
			end
			self.jarak = if self.jarak then self.jarak + (jarak - self.jarak) * math.min(1, dt * 18) else jarak

			for _ = 1, 4 do -- pegas dihitung empat kali per bingkai supaya stabil di fps rendah
				local l = dt / 4
				self.pegasV += (self.pegas * -1900 - self.pegasV * 17) * l
				self.pegas += self.pegasV * l
				self.putarV += (self.putar * -1500 - self.putarV * 15) * l
				self.putar += self.putarV * l
			end
			self.derau *= math.exp(-dt * 5.5)
			self.jam += dt
			local function n(biji: number): number
				return math.noise(self.jam * 16, biji) * self.derau
			end
			cam.CFrame = CFrame.new(sasaran)
				* arah
				* CFrame.new(0, 0, self.jarak)
				* CFrame.Angles(0, 0, math.rad(M.halus(k, 6, t)))
				* CFrame.new(self.pegas + Vector3.new(n(1), n(2), 0) * 0.1)
				* CFrame.Angles(math.rad(self.putar.X + n(3)), math.rad(self.putar.Y + n(4)), math.rad(self.putar.Z + n(5)))
			cam.Focus = CFrame.new(sasaran)
			cam.FieldOfView = M.halus(k, 7, t)
		end
		if self.t >= opsi.lama then
			akhiri(self, false)
		end
	end)
	return self
end

return M
