"""Rebuild index.html from the prompt files. Run: python3 build_site.py"""
import json
order=["lesson-plans/lesson-plan-any-subject.md","lesson-plans/practical-lesson-plan.md","schemes-of-work/termly-scheme-of-work.md","assessment/waec-style-questions.md","assessment/jamb-style-questions.md","differentiation/large-class-low-resource.md","differentiation/support-and-extension.md"]
cats={"lesson-plans":"Lesson plans","schemes-of-work":"Schemes of work","assessment":"Exam questions","differentiation":"Adapting lessons"}
P=[]
for f in order:
    t=open("prompts/"+f).read()
    body=t.split("## Prompt")[1].split("## Tips")[0]
    body="\n".join(l[4:] if l.startswith("    ") else l for l in body.strip("\n").split("\n")).strip()
    tips=t.split("## Tips")[1] if "## Tips" in t else ""
    P.append({"id":f.split("/")[1][:-3],"cat":cats[f.split("/")[0]],"title":t.split("\n")[0].lstrip("# ").strip(),
              "prompt":body,"tips":[l[2:] for l in tips.split("\n") if l.startswith("- ")]})
json.dump(P,open("prompts.json","w"),indent=1)
open("index.html","w").write(open("site_template.html").read().replace("__DATA__",json.dumps(P)).replace("__CURR__",open("curriculum.js").read()).replace("__TOPICS__",open("topics.js").read()))
print(len(P),"prompts built")
