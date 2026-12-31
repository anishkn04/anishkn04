// Rebuild with NODE_PATH pointing to node_modules containing @fontsource/anton@4 and opentype.js@1.3.4.
const fs = require('node:fs')
const font = require('opentype.js').loadSync(require.resolve('@fontsource/anton/files/anton-latin-400-normal.woff'))
const black = '#121211', paper = '#fff6df', orange = '#ff5725'
function type(text,x,y,w,h,color) {
  const path = font.getPath(text, 0, 0, 100)
  const {x1,x2,y1,y2} = path.getBoundingBox()
  return `<path fill="${color}" transform="translate(${x} ${y}) scale(${w/(x2-x1)} ${h/(y2-y1)}) translate(${-x1} ${-y1})" d="${path.toPathData(1)}"/>`
}
function output(name,w,h,content) {
  fs.writeFileSync('art/'+name+'.svg',`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" font-family="monospace" font-weight="bold">
${content}
</svg>\n`)
}
const stamp = Array.from({length:8},(_,i)=>`<rect x="-9" y="-59" width="18" height="118" transform="rotate(${i*22.5})"/>`).join('')
output('cover',1080,330,`<title>Anish Neupane — Backend and full-stack engineer, Kathmandu</title>
<style>@media(prefers-reduced-motion:no-preference){.ring{animation:spin 32s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}}</style>
<rect width="1080" height="330" rx="12" fill="${orange}"/>
<g fill="${black}" font-size="21">
<text x="25" y="37">ANISHKN04　 /　 SOFTWARE ENGINEER</text>
<text x="1054" y="37" text-anchor="end">KTM　 +05:45</text>
<path d="M25 55H1055M25 276H1055" stroke="${black}" stroke-width="2"/>
${type('ANISH NEUPANE',25,74,805,182,black)}
<g transform="translate(952 165)">
<circle r="100"/><path id="circle" d="M0 -78A78 78 0 1 1 0 78A78 78 0 1 1 0 -78" fill="none"/>
<g class="ring" fill="${paper}" font-size="17" letter-spacing="2.3">
<text><textPath xlink:href="#circle">KATHMANDU • NEPAL • KATHMANDU • NEPAL •</textPath></text></g>
<g fill="${orange}">${stamp}</g><circle r="14"/>
</g>
<text x="25" y="312">BACKEND　 +　 FULL STACK</text>
<text x="1054" y="312" text-anchor="end">27.7° N　 85.3° E</text>
</g>`)

const projects = [
  ['gtaskbar','GTASKBAR','RUST + GTK4','Google Tasks in my Linux tray',141],
  ['focus','FOCUS MODE','HYPRLAND','Pass a quiz to quit a session',172],
  ['quiz','DRIVING PRACTICE','EN + NE','1,000 questions for Nepal’s roads',239],
  ['imposter','NEPALI IMPOSTER','PARTY GAME','One phone. Three or more players.',231],
  ['uigf','UIGF CONVERTER','JSON','Move wish history between trackers',221],
  ['pulsar','PULSAR COMPANION','ANDROID','Keep ride data between logins',261]
]
projects.forEach(([id,title,stack,line,width],i)=>{
  const dark = [0,3,4].includes(i)
  const bg=dark?'#212120':paper, fg=dark?paper:black
  output(id,376,132,`<title>${title} — ${line}</title>
<path fill="${bg}" stroke="#898577" stroke-opacity=".4" d="M1 1H351L375 25V125H1Z"/>
<g fill="${fg}" font-size="14">
<text x="18" y="25">0${i+1}　 /　 ${stack}</text>
${type(title,18,39,width,39,fg)}
<text x="18" y="106" font-family="sans-serif" font-size="16" font-weight="400">${line}</text>
</g>
<path d="M319 58L344 33M320 33H344V57" stroke="${dark?orange:'#c23809'}" stroke-width="5" fill="none"/>`)
})
