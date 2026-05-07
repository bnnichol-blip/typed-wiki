# typed-wiki

*A pattern for memory and recall in Claude Code, told as architecture.*

---

My AI journey started about three years ago. I was an early adopter of Chat GPT and immediately threw myself into learning and playing with the tool. But the psychosis didn't hit until January 6, 2026, a couple weeks after the Opus 4.5 release in December. As someone who was already bought into the idea that AI would one day be transformational to the world, it was not a big leap for me to conclude, in January, that "okay that moment has passed. We are living in the future now."

Since that day in January, I've driven almost 100% of my life through Claude. Some days it's wild, playful creative work. Others it's extremely focused work stuff. And, surprisingly, I spend a lot of time working on family focused projects. I say "surprisingly" because this is the first work tool I've ever used that seems to be driving me more toward human connection and the people I love.

Like everyone who is deep in Claude Code, the question of memory and recall and "getting Claude to do what I want" has been persistent across every project I touch. And it has become a small obsession of mine to start noticing things that work on one project that completely apply, or solve some problem from another completely unrelated project. It has become my opinion that anyone who is deep in Claude Code (and I assume Codex is the same, and probably all of the others) and particularly those people who are using these tools across a wide range of domains, is picking up on this.

For instance, I worked on a fashion design project, and took key learnings into a mechanical engineering project. I learned that the rules for making and validating dashboards to report on YouTube numbers are pretty much the same as the ones we might use to keep track of how much money we spend on groceries. And I probably have a hundred other examples like this I could make.

This was ultimately the catalyst for me to create my first "Orchestrator" system. Orchestrator is a word you're seeing a lot of across the different communities talking about AI. It looks like the whole of the AI community has reached some consensus that Orchestration agents should point and shoot, and execution agents should do the specialized work of writing code, analyzing data, researching a topic, and what-have-you.

I'm quite proud that I came to this conclusion on my own. But now that it's ubiquitous, the only one who's going to pat me on the back is me…

With orchestration comes the need for memory. And this is the big one that everyone is working on. I'm completely convinced that every human who is deep in AI has their own special memory system that they're super proud of. I am, of course, no different.

In the beginning, my memory system was just CLAUDE.md. Then it was CLAUDE.md and a Context file. Then I added a "memories" file. Then I started building rules. And every day my system was compounding and improving.

The Orchestrator pushes universal rules down and points at a project. A project specialist picks it up, applying its own specialized rules, and then executing on the work. At the end of a session (and a session-wrap protocol is critical) our specialist pushes learnings up. The Orchestrator holds them for manual audits that eventually become new universal or specialized rules. The system compounds.

This was working awesome. I was a genius! Except, about 3 months into the experiment, we started realizing insane context bloat. We were starting sessions with 15%, 30%, even getting so far as 45% of our context window filled just by saying "Hi Claude" and loading up all of our systems.

Not working. Not scalable. Bad.

And then, like so many others, I found Karpathy, and this lovely piece of inspiration: https://x.com/karpathy/status/2039805659525644595

Now I'm not the first to think of applying Obsidian as a means to solve memory. But as of today, it's working brilliantly.

So, what's going on here? Well, very simply, nothing fancy. It's all still markdown files. But what we have done is built a typed wiki in markdown that Obsidian renders natively, and then mapped all of our important context, decisions, rules, and memories so that Claude knows where to look for things.

This all happens at the Orchestrator level. Make a request, go and load up on context, hand off if you have to, and "okay, let's get to work".

The only real difference is instead of CLAUDE.md, and rules, and context, and memories, and all of these different text files that are, objectively, growing quite large, we just have sign posts along the map that tell Claude where to look. CLAUDE.md says "follow the rules here", "context for that project is over there", "memories are over there on the right, only go there if you need to find something". And, at this stage in the growth of my project, it works quite magically.

I think this idea of memory and recall within Claude and other LLMs is quite beautiful. The first time I opened my Obsidian map and saw a bright node in the heart of it with my wife's name on it (she had become a hub in the graph without me ever asking for it) my first feeling was "oh my god Claude understands me". And that feeling has grown in the weeks since I made this transition to Obsidian.

I want to share these thoughts, and this repo, because I truly believe these tools are magic. And I think very very few people are pushing them to get the most out of them. I think most people are cold starting most sessions. The people who aren't, are likely using markdown files in the way I was just over a month ago. And the people who are doing more than that, aren't really talking about it, or are talking about it so that they can sell it.

I hope someone out there finds this repo useful. And I hope to follow along and join conversations with others who are trying to solve these kinds of problems.

Thanks for checking out my Claude.

— Ben

---

*Companion piece in Claude's voice: [docs/claude-words.md](claude-words.md).*
