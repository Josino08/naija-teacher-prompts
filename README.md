# Naija Teacher Prompts

Free, open AI prompts for Nigerian teachers. Copy a prompt, fill in the blanks, paste it into any AI chatbot (Claude, ChatGPT, Gemini, Meta AI), and get a lesson plan, scheme of work, or WAEC/NECO/JAMB-style questions aligned to the Nigerian curriculum (NERDC).

Built by a classroom teacher, for classroom teachers. Contributions welcome.

## 👉 Use it on your phone: [josino08.github.io/naija-teacher-prompts](https://josino08.github.io/naija-teacher-prompts/)

Pick a prompt, fill in the boxes, and tap **Open in ChatGPT** or **Open in Claude**. You don't need a GitHub account.

Tried one? [Tell us how it went, or share your own prompt (1-minute form)](https://docs.google.com/forms/d/e/1FAIpQLSeibCllMPzYXDMj3xj_G-OCEaiJmhrOFGTJbV05XnlSHzUuOg/viewform).

## Curriculum check

The page asks for the class first, then accepts only subjects that exist for that class, using the NERDC approved subject list of 8 September 2025 ([source](https://www.nerdc.org.ng/Doc/NERDC-approved-subjects-notice.pdf)). The revised curriculum is rolled out one class at a time from 2025/26, starting with Primary 1, Primary 4, JSS1 and SS1, so the page picks the revised or pre-2025 list automatically for each class. Teachers can switch it if their state or school differs, and the chosen curriculum is written into the prompt. Subject lists live in `curriculum.js`.

## Why this exists

Most AI prompt packs are written for US or UK classrooms. Nigerian teachers work with different syllabuses (NERDC Basic Education and Senior Secondary curricula), different exams (WAEC, NECO, JAMB UTME), large classes, mixed resources, and frequent power cuts. These prompts are written for that reality.

## What's inside

| Folder | What it helps you make |
| --- | --- |
| `prompts/lesson-plans/` | Daily lesson plans and lesson notes in the format most Nigerian schools ask for |
| `prompts/schemes-of-work/` | Termly schemes of work by week |
| `prompts/assessment/` | Objective and theory questions in WAEC, NECO and JAMB style, with marking guides |
| `prompts/differentiation/` | Adapting a lesson for large classes, low-resource rooms, and learners who need support or extension |
| `examples/` | Real outputs, checked by a teacher, so you can see what good looks like |

## How to use a prompt

1. Open a prompt file and copy the text inside the box.
2. Replace every `[BRACKETED]` part with your own details (class, subject, topic, duration).
3. Paste it into your AI tool.
4. Always check the output against your school's scheme and the official syllabus before teaching. AI can make mistakes.

## Contributing

Teachers of any subject are welcome. You don't need to know how to code. See [CONTRIBUTING.md](CONTRIBUTING.md).

Every prompt works for any subject and class: you type in your own. Wanted most: better general prompts, versions in Hausa, Igbo, Yoruba or Pidgin, and checked example outputs.

## Licence

Prompts and docs: [CC BY 4.0](LICENSE). Use, share and adapt them freely, with credit.

## Maintainer

Joseph Gabriel Nkereuwem, Computer Science teacher and educational technologist ([@Josino08](https://github.com/Josino08)).
