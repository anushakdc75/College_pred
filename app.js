const $ = (s)=>document.querySelector(s);

// tabs
document.querySelectorAll(".tab").forEach(b=>{
  b.addEventListener("click",()=>{
    document.querySelectorAll(".tab").forEach(x=>x.classList.remove("active"));
    document.querySelectorAll(".panel").forEach(x=>x.classList.remove("show"));
    b.classList.add("active");
    document.querySelector(b.dataset.target).classList.add("show");
    window.scrollTo({top:0,behavior:"smooth"});
  });
});

const meter = (p)=> `<div class="meter"><div class="fill" style="width:${Math.max(4,Math.min(100,p))}%"></div></div>`;

document.getElementById("predictBtn").addEventListener("click", async ()=>{
  const rank = Number(document.getElementById("rank").value||0);
  const category = document.getElementById("category").value||"GM";
  const course = document.getElementById("course").value||"Computer Science and Engineering";
  if(!rank || rank<1) return alert("Enter a valid rank");

  const ov = document.getElementById("overview");
  const box = document.getElementById("colleges");
  const tips = document.getElementById("tips");
  ov.innerHTML = "⏳ Predicting...";
  box.innerHTML = ""; tips.innerHTML = "";

  const res = await fetch("/predict",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({rank,category,course})});
  const data = await res.json();

  ov.innerHTML = `<b>Rank:</b> ${data.overview.rank}
                  • <b>Category:</b> ${data.overview.category}
                  • <b>Course:</b> ${data.overview.course}
                  <br>${data.overview.summary}${data.overview.best_for?` — <i>${data.overview.best_for}</i>`:""}`;

  box.innerHTML = (data.colleges||[]).map(c=>{
    const pros = (c.pros||[]).map(x=>`<span class="pill">✅ ${x}</span>`).join("");
    const cons = (c.cons||[]).map(x=>`<span class="pill">⚠️ ${x}</span>`).join("");
    return `
      <div class="card-x">
        <div class="row">
          <div>
            <div style="font-weight:800">${c.college}</div>
            <div style="color:#9db2e0">${c.branch} • ${c.location} • Tier ${c.tier}</div>
          </div>
          <div class="badge">${c.badge||"—"}</div>
        </div>

        <div class="kv">
          <div class="line"><div class="k">Chance</div><div>${c.chance_percent}% ${meter(c.chance_percent)}</div></div>
          <div class="line"><div class="k">Placement</div><div>${c.placement_rate}% ${meter(c.placement_rate)}</div></div>
          <div class="line"><div class="k">Packages</div><div>Avg ${c.packages?.avg_lpa} LPA • High ${c.packages?.highest_lpa} LPA</div></div>
          <div class="line"><div class="k">Fees</div><div>${c.fees_note||"-"}</div></div>
          <div class="line"><div class="k">Vibe</div><div>${c.vibe||"💼 ROI"}</div></div>
          <div class="line"><div class="k">Summary</div><div>${c.summary||""}</div></div>
        </div>

        <div class="pills">${pros}</div>
        <div class="pills">${cons}</div>
        <div class="pills"><span class="pill">🎯 ${c.advice||""}</span></div>
      </div>
    `;
  }).join("");

  tips.innerHTML = data.suggestion ? `<span class="pill">💡 ${data.suggestion}</span>` : "";
});

// Skills advisor
document.getElementById("skillsBtn").addEventListener("click", async ()=>{
  const payload = {
    interests: document.getElementById("interests").value||"",
    strengths: document.getElementById("strengths").value||"",
    goal: document.getElementById("goal").value||"Product Job",
    hours: Number(document.getElementById("hours").value||8),
    course: document.getElementById("course").value||"Computer Science and Engineering"
  };
  const box = document.getElementById("paths");
  const next = document.getElementById("next30");
  box.innerHTML = "⏳ Generating roadmap..."; next.innerHTML = "";

  const res = await fetch("/skills",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
  const data = await res.json();

  box.innerHTML = (data.tracks||[]).map(t=>{
    const skills = (t.skills||[]).map(s=>`<span class="pill">🧩 ${s.name} • ${s.level}</span>`).join("");
    const certs  = (t.certs||[]).map(c=>`<span class="pill">📜 ${c}</span>`).join("");
    const projs  = (t.projects||[]).map(p=>`<span class="pill">🧪 ${p.title}: ${p.deliverable}</span>`).join("");
    const weeks  = (t.plan||[]).map(w=>`<span class="pill">W${w.week}: ${w.focus}</span>`).join("");
    return `
      <div class="card-x">
        <div class="row">
          <div><div style="font-weight:800">${t.title}</div><div style="color:#9db2e0">Job focus: ${t.job_focus}</div></div>
          <div class="badge">📈</div>
        </div>
        <div class="pills">${skills}</div>
        <div class="pills">${certs}</div>
        <div class="pills">${projs}</div>
        <div class="pills">${weeks}</div>
        <div class="pills"><span class="pill">🧭 ${t.placement_roadmap||""}</span></div>
        <div class="pills"><span class="pill">🎯 ${t.advice||""}</span></div>
      </div>
    `;
  }).join("");

  next.innerHTML = (data.next_30_days||[]).map(x=>`<span class="pill">🗓️ ${x}</span>`).join("");
});
