# Contributing

Thank you for helping other teachers. Every prompt you add saves someone hours.

## Easiest way: the form

Not on GitHub? Use the [1-minute form](https://docs.google.com/forms/d/e/1FAIpQLSeibCllMPzYXDMj3xj_G-OCEaiJmhrOFGTJbV05XnlSHzUuOg/viewform) to give feedback or paste a new prompt. The maintainer will add it and credit you.

## Ways to help

- **Add a prompt** for a teaching task that isn't covered. Keep it open to any subject: let teachers type in their own subject and class.
- **Improve a prompt** that gave you a poor result. Tell us what went wrong.
- **Add an example**: run a prompt, check the output carefully, and share it in `examples/`.
- **Translate** a prompt into Hausa, Igbo, Yoruba or Pidgin.
- **Report a problem** by opening an Issue.

## No coding needed

1. Open the folder you want on GitHub, then click **Add file → Create new file**.
2. Name it like `subject-class-task.md` (for example `basic-science-jss2-lesson-plan.md`).
3. Use the template below and click **Propose changes**. GitHub will open a pull request for you.

## Prompt template

```markdown
# [Title]

**Subject:** [Subject]  **Class:** [JSS1–SSS3 or Primary 1–6]  **Exam link:** [WAEC / NECO / JAMB / none]
**Tested with:** [AI tool and date]

Write blanks as `[LABEL, e.g. example]`. The website turns each one into a box for teachers to fill in.

## Prompt

    [Your prompt here, with [BRACKETED] blanks for teachers to fill in]

## Tips

- [What to check or change in the output]
```

## Rules

- Follow the NERDC curriculum where it applies, and name the theme or topic as the syllabus does.
- Never paste real students' names, photos or personal details into a prompt or example.
- Don't copy past exam questions word for word; write questions *in the style of* the exam.
- Be kind in reviews. We're all teachers here.

## Website

The website (`index.html`) is built from the prompt files. After adding a prompt, add its path to `order` in `build_site.py` and run `python3 build_site.py`. If you can't, just open the pull request and the maintainer will do it.

Subject lists for the curriculum check are in `curriculum.js`. If a subject is missing or misnamed, open an Issue with the official source.
