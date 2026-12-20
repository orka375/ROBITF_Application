Add-Type -AssemblyName System.Drawing
$figureRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../DOCUMENTATION/figures/disc-geometry'))
function DiscColor([string]$hex) { [Drawing.ColorTranslator]::FromHtml($hex) }
foreach ($figure in Get-ChildItem -LiteralPath $figureRoot -Filter '*.json') {
    $data = Get-Content -LiteralPath $figure.FullName -Raw | ConvertFrom-Json
    $bitmap = [Drawing.Bitmap]::new([int]$data.width,[int]$data.height)
    $graphics = [Drawing.Graphics]::FromImage($bitmap)
    $graphics.SmoothingMode = [Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $graphics.TextRenderingHint = [Drawing.Text.TextRenderingHint]::AntiAliasGridFit
    foreach ($shape in $data.shapes) {
        if ($shape.kind -eq 'text') {
            $style = if ($shape.bold) { [Drawing.FontStyle]::Bold } else { [Drawing.FontStyle]::Regular }
            $font = [Drawing.Font]::new('Arial',[single]$shape.size,$style,[Drawing.GraphicsUnit]::Pixel)
            $brush = [Drawing.SolidBrush]::new((DiscColor $shape.color))
            $graphics.DrawString([string]$shape.text,$font,$brush,[single]$shape.x,[single]$shape.y)
            $font.Dispose(); $brush.Dispose()
        } elseif ($shape.kind -eq 'rect') {
            $brush = [Drawing.SolidBrush]::new((DiscColor $shape.fill))
            $graphics.FillRectangle($brush,[single]$shape.x,[single]$shape.y,[single]$shape.w,[single]$shape.h)
            $brush.Dispose()
            if ($shape.stroke) {
                $pen = [Drawing.Pen]::new((DiscColor $shape.stroke),1)
                $graphics.DrawRectangle($pen,[single]$shape.x,[single]$shape.y,[single]$shape.w,[single]$shape.h)
                $pen.Dispose()
            }
        } else {
            $pen = [Drawing.Pen]::new((DiscColor $shape.color),[single]$shape.width)
            if ($shape.dash) { $pen.DashStyle = [Drawing.Drawing2D.DashStyle]::Dash }
            $graphics.DrawLine($pen,[single]$shape.x1,[single]$shape.y1,[single]$shape.x2,[single]$shape.y2)
            $pen.Dispose()
        }
    }
    $output = Join-Path $figureRoot ($figure.BaseName+'.png')
    $bitmap.Save($output,[Drawing.Imaging.ImageFormat]::Png)
    $graphics.Dispose(); $bitmap.Dispose()
    Write-Output $output
}
