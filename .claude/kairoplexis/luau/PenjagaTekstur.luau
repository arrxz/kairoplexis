--!strict
-- Menjaga tekstur efek tetap siap di kartu grafis. ModuleScript untuk client, dipanggil sekali saat game mulai.
-- Roblox baru memuat gambar saat pertama kali digambar dan membuangnya setelah belasan detik tidak dipakai, jadi efek singkat
-- bisa selesai sebelum gambarnya muncul. Di sini satu salinan sangat kecil dan hampir tembus dari tiap aset terus digambar.
-- shortcut: semua tekstur menetap di memori; bila ponsel keberatan, panggil hanya saat skill hampir siap dan lepas sesudahnya.
--
-- local lepas = require(path.PenjagaTekstur)(folderAset, { "rbxassetid://..." })
-- lepas() -- berhenti menjaga
local ContentProvider = game:GetService("ContentProvider")
local RunService = game:GetService("RunService")
local TEMBUS = 0.985 -- nilai 1 berarti tidak digambar, jadi tidak ikut dimuat

return function(aset: Instance, gambar: { string }?): () -> ()
	local wadah = Instance.new("Folder")
	wadah.Name = "PenjagaTekstur"
	local jangkar = Instance.new("Part")
	jangkar.Size, jangkar.Transparency = Vector3.one * 0.05, 1
	jangkar.Anchored, jangkar.CanCollide, jangkar.CanQuery, jangkar.CanTouch = true, false, false, false
	jangkar.Parent = wadah
	local papan = Instance.new("BillboardGui")
	papan.Size, papan.LightInfluence, papan.Parent = UDim2.fromOffset(32, 32), 0, jangkar
	for i, id in gambar or {} do
		local l = Instance.new("ImageLabel")
		l.BackgroundTransparency, l.ImageTransparency, l.Image = 1, TEMBUS, id
		l.Size, l.Position, l.Parent = UDim2.fromOffset(4, 4), UDim2.fromOffset(i % 8 * 4, i // 8 * 4), papan
	end
	local bagian: { BasePart }, letak = { jangkar }, { CFrame.new() }
	for _, d in aset:GetDescendants() do
		if d:IsA("MeshPart") then
			local k = d:Clone()
			k.Anchored, k.CanCollide, k.CanQuery, k.CanTouch, k.CastShadow = true, false, false, false, false
			k.Size, k.Transparency, k.Parent = k.Size / math.max(k.Size.X, k.Size.Y, k.Size.Z) * 0.03, TEMBUS, wadah
			table.insert(bagian, k)
			table.insert(letak, CFrame.new(#bagian % 10 * 0.04, -0.1 - #bagian // 10 * 0.04, 0))
		end
	end
	wadah.Parent = workspace
	task.spawn(ContentProvider.PreloadAsync, ContentProvider, { aset, papan })

	local kini = table.create(#letak, CFrame.new())
	local sambungan = RunService.PreRender:Connect(function()
		local cf = workspace.CurrentCamera.CFrame * CFrame.new(-1.2, -0.7, -6)
		for i, l in letak do
			kini[i] = cf * l
		end
		workspace:BulkMoveTo(bagian, kini, Enum.BulkMoveMode.FireCFrameChanged)
	end)
	return function()
		sambungan:Disconnect()
		wadah:Destroy()
	end
end
