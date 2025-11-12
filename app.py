import os, re, json
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from openai import OpenAI
from model.predictor import CollegePredictor

load_dotenv()
app = Flask(__name__, static_folder="static", template_folder="templates")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
predictor = CollegePredictor()

def gpt_json(prompt: str, schema: str, temperature=0.35, max_retries=2):
    sys = "Return ONLY a single valid JSON object (no markdown, no commentary)."
    for _ in range(max_retries+1):
        try:
            resp = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role":"system","content":sys},{"role":"user","content":f"{prompt}\n\nSchema:\n{schema}"}],
                temperature=temperature,
            )
            raw = resp.choices[0].message.content.strip()
            raw = re.sub(r"^```(?:json)?|```$", "", raw, flags=re.MULTILINE).strip()
            return json.loads(raw)
        except Exception:
            continue
    return None

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(force=True)
    rank     = int(data.get("rank", 5000))
    category = data.get("category", "GM")
    course   = data.get("course", "Computer Science and Engineering")

    # Step 1: ML shortlist + heuristic fields (tier/placement%)
    base = predictor.predict(rank, category, course, top_n=12)

    # Step 2: Ask GPT to enrich EACH college (summary, vibe, advice, badge)
    schema = """
{
  "overview": {"summary": "string", "best_for":"string"},
  "colleges": [
    {
      "college":"string","branch":"string",
      "badge":"Top Pick|Great Value|Close Call|—",
      "vibe":"🎉 Campus Life|🔥 Placements|💼 ROI|🔬 Research|🌿 Calm Campus",
      "summary":"string",
      "advice":"string"
    }
  ],
  "suggestion":"string"
}
"""
    lines = []
    for r in base:
        lines.append(f"- {r['college']} | {r['branch']} | Tier {r['tier']} | Chance {r['chance_percent']}% | Placement {r['placement_rate']}% | Avg {r['packages']['avg_lpa']}L | High {r['packages']['highest_lpa']}L | Fees: {r['fees_note']}")

    prompt = f"""
You are a precise college counselor. A KCET candidate (Rank {rank}, Category {category}) wants **{course}**.
We already computed numeric fields (chance %, placement %, packages, tier). DO NOT change numbers.
Your job: label & summarize each college concisely for students.

For each college:
- badge: Top Pick (elite & high chance), Great Value (ROI), Close Call (borderline), or —.
- vibe: choose **one** from [🎉 Campus Life, 🔥 Placements, 💼 ROI, 🔬 Research, 🌿 Calm Campus].
- summary: one crisp line, concrete and distinct (lab strength, recruiters, faculty, culture).
- advice: one line of guidance (who should prioritize it and why).

Keep text tight and non-repetitive. Avoid generic phrases.

Shortlist:
{chr(10).join(lines)}
"""
    enriched = gpt_json(prompt, schema)
    # Minimal fallback if GPT fails
    if not enriched:
        enriched = {
            "overview":{"summary":"Top picks by tier + chance + placement rate.","best_for":"Balanced options"},
            "colleges":[
                {"college":r["college"],"branch":r["branch"],"badge":"Top Pick" if i==0 else "—",
                 "vibe":"🔥 Placements" if r["placement_rate"]>80 else "💼 ROI",
                 "summary":"Strong core + active recruiters; good peer group.",
                 "advice":"Keep as target if fee and commute are fine."}
                for i,r in enumerate(base[:8])
            ],
            "suggestion":"Lock 1 safe, 2 target, and 1 dream option."
        }

    # Step 3: merge GPT fields back into rich cards for UI
    gpt_map = {(c["college"], c["branch"]): c for c in enriched.get("colleges", [])}
    cards = []
    for r in base:
        g = gpt_map.get((r["college"], r["branch"]))
        badge   = g["badge"]   if g else "—"
        vibe    = g["vibe"]    if g else "💼 ROI"
        summary = g["summary"] if g else "Good overall option."
        advice  = g["advice"]  if g else "Consider as target choice."

        cards.append({
            "college": r["college"],
            "branch": r["branch"],
            "location": r["location"],
            "tier": r["tier"],
            "chance_percent": r["chance_percent"],
            "placement_rate": r["placement_rate"],
            "packages": r["packages"],
            "fees_note": r["fees_note"],
            "pros": r["pros"], "cons": r["cons"],
            "badge": badge, "vibe": vibe, "summary": summary, "advice": advice
        })

    # final hard sort: Top Pick first, then score by tier & chance
    order_badge = {"Top Pick":3, "Great Value":2, "Close Call":1, "—":0}
    cards.sort(key=lambda x: (order_badge.get(x["badge"],0), x["tier"], x["chance_percent"]), reverse=True)

    payload = {
        "overview": {
            "rank": rank, "category": category, "course": course,
            "summary": enriched["overview"].get("summary","Best matches for your profile"),
            "best_for": enriched["overview"].get("best_for","")
        },
        "colleges": cards[:10],
        "suggestion": enriched.get("suggestion","Compare labs, recruiters, fees, and commute.")
    }
    return jsonify(payload)

@app.route("/skills", methods=["POST"])
def skills():
    data = request.get_json(force=True)
    interests = data.get("interests","")
    strengths = data.get("strengths","")
    goal      = data.get("goal","Product Job")
    hours     = data.get("hours", 8)
    course    = data.get("course","Computer Science and Engineering")

    schema = """
{
  "tracks":[
    {"title":"string","job_focus":"High|Medium|Low",
     "skills":[{"name":"string","level":"Beginner|Intermediate|Advanced"}],
     "projects":[{"title":"string","deliverable":"string","tools":["string"]}],
     "certs":["string","string","string"],
     "plan":[{"week":1,"focus":"string"},{"week":2,"focus":"string"},{"week":3,"focus":"string"},{"week":4,"focus":"string"},{"week":5,"focus":"string"},{"week":6,"focus":"string"},{"week":7,"focus":"string"},{"week":8,"focus":"string"}],
     "placement_roadmap":"string",
     "advice":"string"
    }
  ],
  "next_30_days":["string","string","string"]
}
"""
    prompt = f"""
Create 3 job-focused learning tracks for **{course}**.
Student: Interests={interests}; Strengths={strengths}; Goal={goal}; Time/week={hours}h.

Each track must include:
- job_focus (High/Medium/Low),
- specific skills with levels,
- 2 real portfolio projects (with deliverable + tools),
- 3 certs (Coursera/Google/AWS/etc),
- 8-week plan (weekly focus),
- placement_roadmap (how to reach interviews),
- one-line advice.
Then give a next_30_days checklist (3 items). JSON only.
"""
    out = gpt_json(prompt, schema)
    if not out:
        out = {
            "tracks":[
                {"title":"AI Engineer","job_focus":"High",
                 "skills":[{"name":"Python","level":"Advanced"},{"name":"ML","level":"Intermediate"},{"name":"DSA","level":"Intermediate"}],
                 "projects":[
                    {"title":"Retrieval QA chatbot","deliverable":"Deployed bot with docs index","tools":["Python","FAISS","FastAPI"]},
                    {"title":"Image classifier","deliverable":"Notebook + metrics report","tools":["PyTorch","scikit-learn"]}
                 ],
                 "certs":["Coursera ML","Google Data Analytics","AWS Cloud Practitioner"],
                 "plan":[
                    {"week":1,"focus":"Python + NumPy refresh"},
                    {"week":2,"focus":"Pandas + EDA"},
                    {"week":3,"focus":"ML basics (sklearn)"},
                    {"week":4,"focus":"Project 1: data + pipeline"},
                    {"week":5,"focus":"Project 1: model + eval"},
                    {"week":6,"focus":"Project 2: CNN starter"},
                    {"week":7,"focus":"Deploy + GitHub README"},
                    {"week":8,"focus":"Mock interviews + resume"}
                 ],
                 "placement_roadmap":"Ship 2 projects, post on LinkedIn, apply to 15 roles/week, do 2 mock interviews/week.",
                 "advice":"Keep projects small but polished; show live demos."
                }
            ],
            "next_30_days":["Finish 1 cert","Ship 1 project","Publish resume + portfolio"]
        }
    return jsonify(out)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
