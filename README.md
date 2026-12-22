# Write in Your Voice

A Claude skill for research emails, applications, and technical explanations. It looks for the detail that explains why you care, keeps your phrasing where it works, and asks when the story is missing.

### What changes?

Imagine a student asking a lab for help with a sensor project.

**First draft**

> I am deeply inspired by your pioneering work in environmental monitoring and would be grateful for any opportunity to learn from you.

**What the student added when asked what went wrong**

> My air sensor spikes every time the kettle boils. I saw your lab tests sensors in humid rooms. I want to know how you control for steam.

**A possible rewrite**

> Every time I boil water, my air quality sensor flags a pollution spike. I saw that your lab tests sensors in humid rooms. How do you check whether a spike comes from steam?

The third version depends on the student's answer. If all you give Claude is the first draft, the skill tells it to ask for the missing detail.

## Install

Download [write-in-your-voice.zip](write-in-your-voice.zip) using GitHub's **Download raw file** button. Use this small ZIP for Claude. GitHub's repository download also contains the development files.

In [Claude Plugins](https://claude.ai/plugins), choose **Add → Upload plugin** and select the ZIP. Check that the skill is enabled. See [Claude's installation guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) for other layouts.

## Try it

> Use Write in Your Voice to edit my email. Ask me what you need before drafting. Keep the technical claim precise and end with one question. Here's my draft …

For a closer match, paste a short example you wrote for a similar reader. Label the sample and the draft separately. You can ask for a reusable voice brief to paste into future conversations. Keep personal samples out of public issues and commits.

## How it works

The complete skill lives in [SKILL.md](skills/write-in-your-voice/SKILL.md). It gives Claude editing instructions. It has no runtime scripts, external services, or separate storage. Anything you paste into Claude is still processed by Claude. Check factual claims and follow any authorship rules that apply to your submission.

## Develop

Edit the skill, then run `python3 package_skill.py` from this folder with Python 3.9 or later. It checks the header, rebuilds the upload ZIP from the skill alone, and verifies the archived bytes. No dependencies are required. Try the [manual cases](EVALUATION.md) in fresh chats before submitting a change. Use fictional examples.
