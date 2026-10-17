--[[
iconos-pdf.lua — Iconografía editorial en PDF (XeLaTeX / Tectonic).

Las fuentes de texto (DejaVu, Latin Modern) no contienen los iconos de la Guía
Editorial (📘 💡 ⚠ 🔍 🧪 📖 📝 🎯 🔗 …) y XeLaTeX no dibuja emoji en color, así
que cada icono se envuelve en {\iconfont …}, una fuente de símbolos monocroma
declarada en tools/pandoc/pdf-header.tex (por defecto Symbola, paquete
fonts-symbola). Si se cambia allí, exportar ICON_FONT con el mismo nombre para
desactivar las sustituciones específicas de Symbola. Solo actúa en LaTeX/PDF.
]]

local ICON_FONT = os.getenv("ICON_FONT") or "Symbola"

-- Symbola (fonts-symbola de Debian/Ubuntu) no incluye los pictogramas de
-- Unicode 11; se sustituyen por equivalentes monocromos presentes en la fuente.
local SUSTITUTOS = {
  [0x1F9EA] = 0x2697, -- 🧪 laboratorio      -> ⚗ alambique
  [0x1F9ED] = 0x2388, -- 🧭 competencias     -> ⎈ timón
}

local function is_icon(cp)
  return (cp >= 0x2300 and cp <= 0x23FF)   -- técnico (⏱)
      or (cp >= 0x2600 and cp <= 0x27BF)   -- símbolos y dingbats (⚠ ✏ ✅)
      or (cp >= 0x1F300 and cp <= 0x1FAFF) -- pictogramas y emoji
end

local function split(text)
  local out, buf = {}, {}
  local function flush()
    if #buf > 0 then table.insert(out, pandoc.Str(table.concat(buf))); buf = {} end
  end
  for _, cp in utf8.codes(text) do
    if cp == 0xFE0F then
      -- selector de variación emoji: se descarta
    elseif is_icon(cp) then
      flush()
      if ICON_FONT == "Symbola" and SUSTITUTOS[cp] then cp = SUSTITUTOS[cp] end
      local ch = utf8.char(cp)
      table.insert(out, pandoc.RawInline("latex",
        "\\texorpdfstring{{\\iconfont " .. ch .. "}}{" .. ch .. "}"))
    else
      table.insert(buf, utf8.char(cp))
    end
  end
  flush()
  return out
end

function Str(el)
  if not FORMAT:match("latex") then return nil end
  local needs = false
  for _, cp in utf8.codes(el.text) do
    if is_icon(cp) or cp == 0xFE0F then needs = true break end
  end
  if needs then return split(el.text) end
end

-- Bloques sin resaltado (```prompt, ```text, sin lenguaje): Pandoc los emite
-- como verbatim, que no admite ajuste de línea. Se reemiten con fvextra.
local SIN_RESALTADO = { prompt = true, text = true, [""] = true }

function CodeBlock(el)
  if not FORMAT:match("latex") then return nil end
  local lang = el.classes[1] or ""
  if not SIN_RESALTADO[lang] then return nil end
  return pandoc.RawBlock("latex",
    "\\begin{Verbatim}[breaklines,breakanywhere,fontsize=\\small,frame=leftline,framesep=3mm]\n"
    .. el.text .. "\n\\end{Verbatim}")
end

return { { Str = Str, CodeBlock = CodeBlock } }
