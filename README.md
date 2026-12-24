Get-Clipboard | Set-Content README.md -Encoding utf8
Get-Content README.md -TotalCount 3
git add README.md
git commit -m "docs: update README"
git push
