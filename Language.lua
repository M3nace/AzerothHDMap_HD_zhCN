-- Simplified Chinese maps for Azeroth HD Map.
-- Core with map-language support (AHD_LANG_SUPPORT): nothing to do here, the core picks
-- the Simplified Chinese art when the map language is Simplified Chinese (Auto on a Simplified Chinese client).
-- Older core: this pack is a style of its own, "HD CN" (map's Style button, or /ahd style HD_CN).
-- On a Simplified Chinese client we switch the English "hd" style to it once, the first time this pack loads.
local STYLE = "HD_CN"
local f = CreateFrame("Frame")
f:RegisterEvent("PLAYER_LOGIN")
f:SetScript("OnEvent", function()
    AzerothHDMapCNDB = AzerothHDMapCNDB or {}
    local db = AzerothHDMapDB
    if AHD_LANG_SUPPORT or not db or AzerothHDMapCNDB.autoPicked then return end
    AzerothHDMapCNDB.autoPicked = true
    if GetLocale() == "zhCN" and (db.style == nil or db.style == "hd") then
        db.style, db.lastStyle = STYLE, STYLE
        local btn = _G.AzerothHDMapStyleButton
        if btn and btn.Update then btn:Update() end
        print("|cff33ccffAzerothHDMap|r: 已启用简体中文地图（点击地图上的 Style 按钮，或输入 /ahd style hd 可切换回英文地图）。")
    end
end)
