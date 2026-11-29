// Gabungkan template + SVG Illustrator → satu HTML mandiri
const fs=require('fs');const [tpl,svg,out]=process.argv.slice(2);
const s=fs.readFileSync(svg,'utf8').replace(/<\?xml[^>]*\?>/,'');
fs.writeFileSync(out,fs.readFileSync(tpl,'utf8').replace('<!--SVG_SOURCE-->',s));
