param([Parameter(Mandatory)][string]$Version, [Parameter(Mandatory)][string]$Destination)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$style = [System.Drawing.FontStyle]::Bold
$face = [System.Drawing.FontFamily]::new("Segoe UI")
$label = "Tradução LucianoNeo  •  Fork DigoTK  •  " + $Version.Replace('-beta.', ' beta ')
$bitmap = [System.Drawing.Bitmap]::new(584,40)
$graphics = [System.Drawing.Graphics]::FromImage($bitmap)
$graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$glyphs = [System.Drawing.Drawing2D.GraphicsPath]::new()
$outline = [System.Drawing.Pen]::new([System.Drawing.Color]::FromArgb(255,29,27,34),5.8)
$outline.LineJoin = 'Round'
try {
    $glyphs.AddString($label,$face,[int]$style,26,[System.Drawing.PointF]::Empty,[System.Drawing.StringFormat]::GenericTypographic)
    $rect = $glyphs.GetBounds()
    $ratio = [Math]::Min(572 / $rect.Width, 26 / $rect.Height)
    $graphics.TranslateTransform(292,19)
    $graphics.ScaleTransform($ratio,$ratio)
    $graphics.TranslateTransform(-($rect.X + $rect.Width / 2),-($rect.Y + $rect.Height / 2))
    $graphics.DrawPath($outline,$glyphs)
    $graphics.FillPath([System.Drawing.Brushes]::White,$glyphs)
    $bytes = [byte[]]::new(584*40*4)
    $index = 0
    for ($y=0; $y -lt 40; $y++) {
        for ($x=0; $x -lt 584; $x++) {
            $pixel = $bitmap.GetPixel($x,$y)
            $bytes[$index++]=$pixel.R
            $bytes[$index++]=$pixel.G
            $bytes[$index++]=$pixel.B
            $bytes[$index++]=$pixel.A
        }
    }
    [IO.File]::WriteAllBytes($Destination,$bytes)
} finally {
    $outline.Dispose()
    $glyphs.Dispose()
    $graphics.Dispose()
    $bitmap.Dispose()
    $face.Dispose()
}
