# OpenHouse Agent Skills

![Six marketing emails from the OpenHouse design gallery: a shoe launch, a gift guide, a homeware sale, a loyalty programme, a travel newsletter and a welcome email](assets/header.jpg)

*Emails from the [OpenHouse](https://openhousecrm.com) design gallery, the standard `email-design-studio` was tuned against.*

Skills for AI agents that do email marketing work, from the team behind
[OpenHouse](https://openhousecrm.com).

| Skill | What it does |
| --- | --- |
| [`email-design-studio`](skills/email-design-studio/) | Designs a finished 600px marketing email from one loose sentence and a folder of photos. |

## email-design-studio

You give it a brief like this, and nothing else:

> weekly deals mail for Curbwell pls, we sell our own sneakers. this week the Alma suede is 20% off for 24h with a code, plus the usual deals. photos: ./photos

It gives you one standalone `email.html`, a rendered preview and a list of every detail it invented.

What it is good at:

- **Deciding what the email is about**: one idea, one dominant visual device, and the gaps in the brief filled with specifics.
- **One module only this brand could have**: a size board for a sneaker deal, a points receipt for a loyalty programme.
- **Editing photos**: it uses the strongest few, shows products large and takes the palette from the pictures.
- **Copy that sounds like a person**: short headlines, concrete nouns, no filler.
- **Checking its own work**: it renders the email and runs fifteen mechanical checks before it is done.

It designs; it does not produce send-ready email code. The output is a design you open in a browser.
Pair it with a builder that knows email clients before you send.

Read more: [The only email design skill you need for 2027](https://openhousecrm.com/blog/the-only-email-design-skill-you-need-for-2027)

### Install

For Claude Code:

```bash
git clone https://github.com/openhousetools/agent-skills.git
cp -R agent-skills/skills/email-design-studio ~/.claude/skills/
pip install playwright pillow
python3 -m playwright install chromium
```

Then ask for an email in a sentence and point at a folder of photos.
