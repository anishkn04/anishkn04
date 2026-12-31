// npm ci --prefix tools && node tools/animate.cjs
const fs = require('node:fs')
const { PNG } = require('pngjs')
const { GIFEncoder, quantize, applyPalette } = require('gifenc')
let seed = 27
const random = () => (seed = seed * 16807 % 2147483647) / 2147483647
const { sin, PI } = Math
function animate(name, w, h, palette, render) {
  const gif = GIFEncoder()
  const colors = [...palette, [0, 0, 0]]
  let prev
  for (let f = 0; f < 80; f++) {
    const pixels = render(f, f * PI / 40)
    if (!f && name === "dawn") {
      const still = new PNG({width:w,height:h})
      pixels.forEach((idx,i)=>still.data.set([...palette[idx],255],i*4))
      fs.writeFileSync("art/dawn.png",PNG.sync.write(still))
    }
    const delta = pixels.slice()
    if (prev) for (let i=0;i<delta.length;i++) if (prev[i]===delta[i]) delta[i]=palette.length
    gif.writeFrame(delta,w,h,{palette:f?undefined:colors,delay:120,dispose:1,
      transparent:!!f,transparentIndex:palette.length,repeat:0})
    prev = pixels
  }
  gif.finish()
  fs.writeFileSync('art/'+name+'.gif',gif.bytes())
}

const src = PNG.sync.read(fs.readFileSync('art/rooftop.png'))
const w=src.width/2, h=src.height/2
const rgba = new Uint8Array(w*h*4)
for(let i=0;i<w*h;i++){
  const j=(Math.floor(i/w)*4*w+2*(i%w))*4
  for(let c=0;c<4;c++) rgba[4*i+c]=(src.data[j+c]+src.data[j+4+c]+src.data[j+8*w+c]+src.data[j+8*w+4+c])/4
}
const palette=quantize(rgba,249)
const base=applyPalette(rgba,palette)
const light=palette.length
palette.push([255,244,210],[136,221,255],[96,120,205],[255,193,101],[5,31,59],[255,160,80])
const stars=Array.from({length:40},()=>[random()*745,random()*37,random()*7])
const lights=[]
for(let i=0;i<16000;i++){
  const x=~~(random()*884),y=~~(140+random()*110),j=(y*w+x)*4
  if(rgba[j]>225&&rgba[j+1]>113&&rgba[j+2]<130) lights.push([x,y,random()*7])
}
animate('night',w,h,palette,(f,t)=>{
  const p=base.slice()
  const dot=(x,y,c)=>{p[Math.round(y)*w+Math.round(x)]=light+c}
  for(const [x,y,a] of stars){
    if(sin(2*t+a)>.55) dot(x,y,2)
    if(sin(2*t+a)>.93){ dot(x,y,0);dot(x-1,y,2);dot(x+1,y,2);dot(x,y-1,2);dot(x,y+1,2) }
  }
  for(const [x,y,a] of lights) if(sin(t+a)>.3){dot(x,y,3);dot(x+1,y,5)}
  if(f>12&&f<28) for(let i=0;i<22;i++){
    const x=543-(f-12)*8+i*2
    if(x<542&&x>426) dot(x,3+(542-x)*.23,i<2?0:i<9?1:2)
  }
  if(f%8<4) for(let y=256;y<261;y++)p.fill(light+4,y*w+740,y*w+749)
  // Ripple the rising steam and the loose ends of the flags.
  for(const [l,r,top,bottom] of [[691,712,222,269],[815,1040,3,76]]){
    for(let x=l;x<r;x++)for(let y=top;y<bottom;y++){
      if(l===691) p[y*w+x]=base[y*w+x+Math.round(2*sin(t*3+y*.24)*(bottom-y)/47)]
      else if(y<8+(x-l)*.32+22) p[y*w+x]=base[(y+Math.round(1.4*sin(t*2+x*.12))) * w+x]
    }
  }
  return p
})

const dawn=[[16,16,42],[40,31,75],[67,51,111],[115,75,147],[179,97,148],[235,126,129],[255,175,121],[255,224,159],[255,244,197]]
const roofs=Array.from({length:90},()=>[5+~~(random()*11),random()])
animate('dawn',720,84,dawn,(f,t)=>{
  const p=new Uint8Array(720*84)
  for(let x=0;x<720;x++) for(let y=0;y<84;y++){
    let c=1+Math.floor((y+3*sin(t))/14)
    if((x-471)**2+(y-49-5*sin(t))**2<420)c=8
    if(y>55+10*sin(x*.03)+5*sin(x*.09)+2*sin(x*.32))c=2
    if(y>62+7*sin(x*.06)+3*sin(x*.11))c=1
    const [height,a]=roofs[x>>3]
    if(y>=84-height)c=x%4===2&&y%4===1&&y<81&&a>.56?6:0
    p[y*720+x]=c
  }
  for(let i=0;i<5;i++){
    const x=~~((f*9+21*i)%720), y=~~(24+7*sin(i*5+t))
    for(let j=-3;j<=3;j++) p[(y-Math.round(Math.abs(j)*sin(t*6+i)))*720+x+j]=0
  }
  return p
})
