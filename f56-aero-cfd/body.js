// The F56 body for the air view: the same car in every run, with its openings cut.
// Match the F4 grilles in f56-aero/clean.py. Installed mm -> trace metres,
// including the 5 mm tyre overlap and the axle-to-nose translation.
function f56Mouths(ducts){
  const point=(x,y,z)=>[x/1000-.441,y/1000-.1705,z/1000+.45-.759266663];
  function mouth(profile,lip,back=475,cap=false){
    const rim=profile.map(([x,y])=>point(x,y,lip));
    const rear=point(0,0,back)[2]; // 475 is the front of the shared radiator chamber
    const planes=[(x,y,z)=>z-rear],walls=[];
    for(let i=0;i<rim.length;i++){
      const a=rim[i],b=rim[(i+1)%rim.length];
      // The profile winds counterclockwise. Positive distances lie inside.
      planes.push((x,y)=>(b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]));
      const c=[b[0],b[1],rear],d=[a[0],a[1],rear];
      walls.push(...a,...b,...c,...a,...c,...d);
    }
    if(cap)for(let i=2;i<rim.length;i++)for(const k of [0,i-1,i])walls.push(rim[k][0],rim[k][1],rear);
    return {planes,walls};
  }
  // The Cooper S brake inlets (f56-aero/brake_geometry.py). The simulated passage turns outboard to the tire from here,
  // so only its mouth is drawn, with a dark back. The standard body was run without them.
  const brake=[[326,216],[428,216],[455,222],[467,250],[468,274],[446,303],[415,305],[325,305],[306,296],[300,280],[300,256],[306,232]];
  return [
    ...(ducts?[mouth(brake,739,650,true),mouth(brake.map(([x,y])=>[-x,y]).reverse(),739,650,true)]:[]),
    mouth([[-288,238],[288,238],[288,320],[-288,320]],699),
    mouth([[-478,588],[478,588],[478,612],[425,660],[-425,660],[-478,612]],660)
  ];
}

// Subtract the two convex throats from every overlaid skin, including trim.
// Keep each polygon outside a plane and clip the remainder on the next one.
// Only the portion inside every plane is discarded. Preserve shared vertices.
function f56Cut(xyz,indices,mouths){
  const v=Array.from(xyz);
  for(const {planes} of mouths){
    const out=[],edges=planes.map(()=>new Map());
    const distance=(plane,i)=>plane(v[3*i],v[3*i+1],v[3*i+2]);
    for(let f=0;f<indices.length;f+=3){
      const a=indices[f],b=indices[f+1],c=indices[f+2];
      if(planes.some(p=>distance(p,a)<=0&&distance(p,b)<=0&&distance(p,c)<=0)){
        out.push(a,b,c);
        continue;
      }
      let poly=[a,b,c];
      for(let k=0;k<planes.length&&poly.length>=3;k++){
        const inside=[],outside=[];
        let i=poly[poly.length-1],di=distance(planes[k],i);
        for(const j of poly){
          const dj=distance(planes[k],j);
          if(di*dj<0){
            const key=i<j?i+':'+j:j+':'+i;
            if(!edges[k].has(key)){
              edges[k].set(key,v.length/3);
              const t=di/(di-dj);
              for(let q=0;q<3;q++)v.push(v[3*i+q]+t*(v[3*j+q]-v[3*i+q]));
            }
            const cut=edges[k].get(key);
            inside.push(cut);outside.push(cut);
          }
          if(dj<=0)outside.push(j);
          if(dj>=0)inside.push(j);
          i=j;di=dj;
        }
        for(let t=2;t<outside.length;t++)out.push(outside[0],outside[t-1],outside[t]);
        poly=inside;
      }
    }
    indices=out;
  }
  return {vertices:new Float32Array(v),triangles:new Uint32Array(indices)};
}

