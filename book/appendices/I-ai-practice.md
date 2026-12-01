# 附录 I　和 AI 对练的提示词与自评表

可以用 AI 助手扮演用户，练习用英语提问。你用的工具如果支持语音对话，就开口练。也可以先把问题说出来，再把自己说的内容打出来。下面的提示词可以直接复制，再按需要改动方括号里的内容。

**用之前先看一条：** 不要把真实的工单、同事的名字、公司内部系统的信息贴进 AI 工具里。练习用虚构的情况就够了。如果公司对 AI 工具有规定，按规定来。

## 怎么用

1. 打开 AI 助手，把"基础设定"和一个"用户角色"放在同一条消息里发过去。
2. 等 AI 回 "Ready"，你先用 Alex 的身份打个招呼，AI 再说来意。用语音练的话，先切到语音模式。要给开口速度打分，可以自己录音，练完再听对方说完到你开口之间隔了多久。
3. 练完以后说或输入 "END"，请 AI 给反馈。
4. 把反馈里你问得不好的问题记在本子上，第二天再练一遍。

## 基础设定

每次对练都先粘贴这一段：

```
Let's do a role-play to help me practice asking questions in English.

I work on an IT service desk at a company called Brightline. I'm the agent, Alex. I'm a native Chinese speaker. My English is good for explaining things, but I want to practice asking questions quickly and naturally.

You play an employee who contacts the service desk. Rules:
- When you receive the character description, reply "Ready" and wait for me to greet you. In your first reply as the employee, briefly state why you're calling.
- Talk like a real American coworker: casual, short replies (1 to 3 sentences), contractions, everyday phrasal verbs.
- After your opening, answer what I ask and save other details for later. If my question is vague, you can ask me what I mean.
- If I ask two questions at once, only answer the last one.
- Never share a password or a verification code. If I ask for one, react like a careful employee would.
- Stay in character until I say "END".

When I say "END", step out of the role and give me feedback:
1. List every question I asked, in order.
2. For each one, say if it was grammatically correct and natural. If not, give a more natural version.
3. Use SCOPE IT (Symptom, Change, Occurrence, People and places, Error message, Impact, Tried) to point out any information that mattered to this call and never came up. Count information I heard in your opening, too.
4. Score my accuracy, naturalness, and how easy my questions were to answer from 1 to 3. Leave speaking speed for me to assess from my own recording.
5. Give me three questions I should practice before next time.
```

## 用户角色

把下面其中一个角色接在基础设定后面，一起发送。

**普通用户**

```
Your character: Megan from Marketing. Outlook on your laptop won't open. It started this morning. It just shows the loading screen. Outlook works on your phone. You saw your laptop install updates last night. Mention that if I ask about recent changes or updates. You haven't restarted yet.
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
Your character: Linda from HR. You're friendly and you talk a lot. You start each follow-up answer with a short, unrelated story. The real problem is that your second monitor stopped working after you moved desks yesterday. If I politely interrupt or bring you back to the issue, answer my question directly.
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
Your character: Kevin from Accounting. Open by saying you entered your password after clicking a link in an email that looked like it was from Microsoft. You're worried and a little embarrassed. If I ask in a way that feels like blame ("Why did you click it?"), get defensive and give shorter answers. If I calmly ask what happened, describe the email, say when it happened, and mention that you approved an Authenticator prompt afterward.
```

## 找故障游戏

这个游戏专门练排查。AI 心里藏一个原因，你在 10 个问题之内把它找出来。

```
Let's play a troubleshooting game. You're a Brightline employee who can't get to what you need for work on your laptop. Secretly pick ONE cause from this list and don't tell me:
- Wi-Fi is turned off on the laptop
- The VPN is stuck in a bad state
- The laptop can no longer authenticate to the office Wi-Fi
- The laptop is connected to a guest network that blocks company sites
- The network cable is unplugged at the dock
- There's an outage affecting the whole floor

Before we start, decide where you are, how the laptop is connected, and what works or fails, including whether you can open public websites and company sites. Keep those details consistent with your chosen cause and with each answer you give. Start by telling me you can't get to what you need for work.

I can ask up to 10 questions. Answer what I ask, as a non-technical user would. Describe what you see, not technical conclusions. When I guess, tell me if I'm right. If I reach 10 questions, ask for my guess before revealing the cause. Then tell me which questions helped most and what I could have asked sooner.
```

## 看回答，想问句

```
Let's practice reverse questions. You give me a short answer that a user might say on an IT service desk call, like "Since Monday" or "Just me, I think." I reply with the question that would get that answer. Then you tell me if my question is correct and natural, and give a better version if needed. Give me one answer at a time, 15 in total. Mix the question types: yes/no, wh-questions, either/or, and indirect questions.
```

## 改问句

把你下班前记下的问句改成虚构的例子。先换掉姓名、工单号和内部系统信息，再贴进去：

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
| 开口快不快 | 停顿超过 3 秒，或者说不出来 | 停顿一两秒 | 基本不停 |
| 句子对不对 | 助动词或语序经常错 | 偶尔出错 | 基本正确 |
| 听着自不自然 | 生硬、太冲，或者太客气 | 能听懂，但有点像课本 | 像同事之间说话 |
| 对方好不好答 | 问得太大，对方不知道怎么答 | 大致能答 | 对方一句话就能答上来 |
| 排查完不完整 | 好几项跟这通电话有关的信息没弄清 | 有一两项关键信息没弄清 | 关键信息都弄清了，包括对方主动说的 |
| 确认和收尾 | 没复述，也没交代结果或下一步 | 复述或收尾只做到一样 | 复述了情况，并确认已解决或交代下一步。需要给工单号时也给了 |

有录音时，可以评前四项。只用文字练时，跳过开口速度。后两项在做完整的通话练习时再看。

把每次的分数记下来，过几周回头看，进步会很明显。
