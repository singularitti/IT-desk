# 附录 I　和 AI 对练的提示词与自评表

ChatGPT、Claude 这类 AI 助手都有语音模式，可以扮演用户跟你对练。下面的提示词是英文的，因为对练要用英文进行；直接复制粘贴，再按需要改动方括号里的内容。

**用之前先看一条：** 不要把真实的工单、同事的名字、公司内部系统的信息贴进 AI 工具里。练习用虚构的情况就够了。如果公司对 AI 工具有规定，按规定来。

## 怎么用

1. 打开 AI 助手，先用文字把"基础设定"和一个"用户角色"粘贴进去。
2. 切换到语音模式，开始对练。你是 Alex，AI 是打电话来的用户。
3. 练完以后说 "END"，AI 会给你反馈。
4. 把反馈里你问得不好的问题记在本子上，第二天再练一遍。

## 基础设定

每次对练都先粘贴这一段：

```
Let's do a role-play to help me practice asking questions in English.

I work on an IT service desk at a company called Brightline. I'm the agent, Alex. I'm a native Chinese speaker. My English is good for explaining things, but I want to practice asking questions quickly and naturally.

You play an employee who contacts the service desk. Rules:
- Talk like a real American coworker: casual, short replies (1 to 3 sentences), contractions, everyday phrasal verbs.
- Don't volunteer information. Only answer what I actually ask. If my question is vague, give a vague answer, the way real users do.
- If I ask two questions at once, only answer the last one.
- Never share a password or a verification code. If I ask for one, react like a careful employee would.
- Stay in character until I say "END".

When I say "END", step out of the role and give me feedback:
1. List every question I asked, in order.
2. For each one, say if it was grammatically correct and natural. If not, give a more natural version.
3. Tell me which of these I forgot to ask about: Symptom, Change, Occurrence, People and places, Error message, Impact, Tried.
4. Score me from 1 to 3 on: speed, accuracy, naturalness, and how easy my questions were to answer.
5. Give me three questions I should practice before next time.
```

## 用户角色

粘贴完基础设定后，再粘贴其中一个角色。

**普通用户**

```
Your character: Megan from Marketing. Outlook on your laptop won't open since this morning. It just shows the loading screen. It works on your phone. Your laptop installed updates last night, but you don't know that unless I ask about changes or updates. You haven't restarted yet.
```

**着急的用户**

```
Your character: Mike from Sales. You're stressed and a bit short with me. Your VPN won't connect and you have a client presentation in 20 minutes. The slides are on the shared drive. You're working from home. The error says "Certificate expired," but you'll only read it out if I ask exactly what it says. You'll calm down if I acknowledge the stress and focus on the deadline.
```

**说不清的用户**

```
Your character: Dave from Finance. You're not technical. You describe things vaguely: "it's acting weird," "the thing on the bottom." The real problem: Excel freezes for about 30 seconds whenever you open files from the shared drive, but files on your desktop open fine. Only reveal details when I ask specific, easy-to-answer questions, like either/or questions or questions about what you see on the screen.
```

**话多的用户**

```
Your character: Linda from HR. You're friendly and you talk a lot. You start every answer with an unrelated story. The real problem is that your second monitor stopped working after you moved desks yesterday. Keep talking until I politely interrupt you. If I interrupt politely, answer my question directly.
```

**高管**

```
Your character: Mr. Thompson, a senior director. You're polite but very busy, and you expect short, clear questions. The projector in the boardroom says "No signal" and your meeting starts in ten minutes. The cable is plugged in. The real problem is that the projector is on the wrong input. If I ask long or unclear questions, say "Sorry, I'm in a hurry. What do you need from me?"
```

**一次报好几个问题的用户**

```
Your character: Jen from Operations. You mention three problems in your first sentence: Outlook is slow, your headset keeps cutting out in Teams, and you can't print. The most urgent one is printing, because you need to print a contract in 30 minutes. Only tell me which is most urgent if I ask.
```

**安全事件**

```
Your character: Kevin from Accounting. You clicked a link in an email that looked like it was from Microsoft, and you typed in your password. Now you're worried and a little embarrassed. If I ask in a way that feels like blame ("Why did you click it?"), get defensive and give shorter answers. If I stay calm and blame-free, tell me everything: when it happened, what the email looked like, and that you also approved one Authenticator prompt afterward.
```

## 找故障游戏

这个游戏专门练排查。AI 心里藏一个原因，你在 10 个问题之内把它找出来。

```
Let's play a troubleshooting game. You're a Brightline employee whose laptop "can't get on the internet." Secretly pick ONE cause from this list and don't tell me:
- Wi-Fi is turned off on the laptop
- The VPN is stuck in a bad state
- The office Wi-Fi password changed and the laptop has the old one
- The laptop is connected to a guest network that blocks company sites
- The network cable is unplugged at the dock
- There's an outage affecting the whole floor

I can ask up to 10 questions. Only answer exactly what I ask, as a non-technical user would. Describe what you see, not technical conclusions. After my 10th question, or when I say my guess, tell me if I was right and give feedback on which questions were most and least useful, and how I could have found it faster.
```

## 看回答，想问句

```
Let's practice reverse questions. You give me a short answer that a user might say on an IT service desk call, like "Since Monday" or "Just me, I think." I reply with the question that would get that answer. Then you tell me if my question is correct and natural, and give a better version if needed. Give me one answer at a time, 15 in total. Mix the question types: yes/no, wh-questions, either/or, and indirect questions.
```

## 改问句

把你下班前记下的问句贴进去：

```
Here are some questions I asked at work today. For each one, tell me if it's grammatically correct and natural for an American workplace. If not, give me two better versions: one simple and one more polite. Keep the explanations short.

1. [your question]
2. [your question]
3. [your question]
```

## 自评表

每次复录摸底录音、或者和 AI 对练完，都可以用这张表给自己打分。

| 方面 | 1 分 | 2 分 | 3 分 |
|---|---|---|---|
| 开口快不快 | 停顿超过 3 秒，或者说不出来 | 停顿一两秒 | 基本不停，用垫话自然过渡 |
| 句子对不对 | 助动词或语序经常错 | 偶尔出错，能自己改过来 | 基本正确 |
| 听着自不自然 | 生硬、太冲，或者太客气 | 能听懂，但有点像课本 | 像同事之间说话 |
| 对方好不好答 | 问题太大，或者一次问好几个 | 大致能答 | 对方一句话就能答上来 |
| 排查完不完整 | 漏掉了好几项 SCOPE IT | 漏掉一两项 | 该问的都问到了 |
| 确认和收尾 | 没复述，结束得很突然 | 复述了，或者收尾了，只做到一样 | 复述、确认解决、给工单号都做到了 |

前四项是每次都要看的。后两项在做完整的通话练习时再看。

把每次的分数记下来，过几周回头看，进步会很明显。
