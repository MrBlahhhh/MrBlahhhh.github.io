-- MINI R53 DME tuning broadcast (CAN 0x6E0, version 2) for RaceCapture.
-- Paste into the Scripting page and write it to the unit. CAN1 at 500 kbit/s.
-- The channels update 25 times a second. A channel only changes while its field is valid;
-- R53Valid has one bit per field (bit 0 SparkAdv1 ... bit 22 KnockRet3).
local BUS = 0
setTickRate(50)
local c = {}
c.Spark1 = addChannel("SparkAdv1", 25, 2, -30, 72, "deg")
c.Spark2 = addChannel("SparkAdv2", 25, 2, -30, 72, "deg")
c.Spark3 = addChannel("SparkAdv3", 25, 2, -30, 72, "deg")
c.Spark4 = addChannel("SparkAdv4", 25, 2, -30, 72, "deg")
c.KnockLevel = addChannel("KnockLvl", 25, 0, 0, 65535, "")
c.KnockEnergy = addChannel("KnockEgy", 25, 0, 0, 65535, "")
c.KnockRetard0 = addChannel("KnockRet0", 25, 2, -30, 72, "deg")
c.KnockFloor = addChannel("KnockFloor", 25, 2, 0, 5, "V")
c.MAF = addChannel("MAF", 25, 1, 0, 1000, "kg/h")
c.MAPTarget = addChannel("MAPTarget", 25, 2, 0, 240, "kPa")
c.ThrottleTarget = addChannel("TPSTarget", 25, 2, 0, 100, "%")
c.STFT = addChannel("STFT", 25, 2, -100, 100, "%")
c.LTFT = addChannel("LTFT", 25, 2, -100, 100, "%")
c.RPM = addChannel("RPM", 25, 0, 0, 8000, "rpm")
c.Throttle = addChannel("TPS", 25, 2, 0, 100, "%")
c.Coolant = addChannel("EngineTemp", 25, 1, -48, 143, "C")
c.MAP = addChannel("MAP", 25, 2, 0, 240, "kPa")
c.BlowerInlet = addChannel("BlowerIn", 25, 2, 0, 240, "kPa")
c.IAT = addChannel("IAT", 25, 1, -48, 143, "C")
c.Load = addChannel("Load", 25, 2, 0, 100, "%")
c.KnockRetard1 = addChannel("KnockRet1", 25, 2, -30, 72, "deg")
c.KnockRetard2 = addChannel("KnockRet2", 25, 2, -30, 72, "deg")
c.KnockRetard3 = addChannel("KnockRet3", 25, 2, -30, 72, "deg")
c.Valid = addChannel("R53Valid", 25, 0, 0, 8388607, "")
local valid = 0
local hi, hiSeq = {}, {}
local function u16(d, i) return d[i] * 256 + d[i + 1] end
local function s8(v) if v > 127 then return v - 256 end return v end
local function s16(v) if v > 32767 then return v - 65536 end return v end
local function bit(n) return math.floor(valid / 2 ^ n) % 2 == 1 end
local function put(key, n, v) if bit(n) then setChannel(c[key], v) end end
local function page(d)
  local p = d[2]
  if p == 0 then
    valid = d[5] + d[6] * 256 + d[7] * 65536  -- bits 0..23; bit 22 is the highest in use
    setChannel(c.Valid, valid)
  elseif p == 1 then
    put('Spark1', 0, d[3] * -0.375 + 72)
    put('Spark2', 1, d[4] * -0.375 + 72)
    put('Spark3', 2, d[5] * -0.375 + 72)
    put('Spark4', 3, d[6] * -0.375 + 72)
    put('KnockLevel', 4, d[7])
    hi.KnockEnergy = d[8]; hiSeq.KnockEnergy = d[1]
  elseif p == 2 then
    if hiSeq.KnockEnergy == d[1] then put('KnockEnergy', 5, hi.KnockEnergy * 256 + d[3]) end
    put('KnockRetard0', 6, s16(u16(d, 4)) * 0.00145914396887)
    put('KnockFloor', 7, u16(d, 6) * 0.00489)
    hi.MAF = d[8]; hiSeq.MAF = d[1]
  elseif p == 3 then
    if hiSeq.MAF == d[1] then put('MAF', 8, (hi.MAF * 256 + d[3]) * 0.25) end
    put('MAPTarget', 9, u16(d, 4) * 0.00366216)
    put('ThrottleTarget', 10, u16(d, 6) * 0.001823)
    hi.STFT = d[8]; hiSeq.STFT = d[1]
  elseif p == 4 then
    if hiSeq.STFT == d[1] then put('STFT', 11, (s16(hi.STFT * 256 + d[3])) * 0.0015259) end
    put('LTFT', 12, s16(u16(d, 4)) * 0.0015259)
    put('RPM', 13, u16(d, 6))
    put('Throttle', 14, d[8] * 0.46863)
  elseif p == 5 then
    put('Coolant', 15, d[3] * 0.75 + -48)
    put('MAP', 16, u16(d, 4) * 0.00366216)
    put('BlowerInlet', 17, u16(d, 6) * 0.00366216)
    put('IAT', 18, d[8] * 0.75 + -48)
  elseif p == 6 then
    put('Load', 19, d[3] * 0.392156862745)
    put('KnockRetard1', 20, s8(d[4]) * 0.373540856031)
    put('KnockRetard2', 21, s8(d[5]) * 0.373540856031)
    put('KnockRetard3', 22, s8(d[6]) * 0.373540856031)
  end
end
function onTick()
  for n = 1, 40 do
    local id, ext, d = rxCAN(BUS, 0)
    if id == nil then break end
    if id == 1760 and ext == 0 and #d == 8 and d[2] < 7 then page(d) end
  end
end
