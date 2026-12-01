# 第 13 章　SCOPE IT 排查七问

用户说 "My Outlook isn't working." 可能的原因有几十种：网断了、密码过期了、邮箱满了、昨晚更新出了问题、电脑本身有毛病……想到哪问到哪，很容易问了十几个问题还没头绪，用户也会越来越不耐烦。

这一章给你一张清单，叫 SCOPE IT。scope 在英语里有"弄清范围"的意思，IT 同事常说 "Let's scope the issue."，也就是先把问题的范围弄清楚。这七个字母分别提醒你问七个方面。清单不是剧本，不用每次七个都问，但有了它，你就不会漏掉要紧的东西，也不会在卡壳时不知道下一个该问什么。

## 七个方面

| 字母 | 问什么 | 为什么要问 |
|---|---|---|
| **S** Symptom | 具体是什么现象，正常应该是什么样 | "不能用"太笼统，要知道到底发生了什么 |
| **C** Change | 最近有什么变化 | 很多问题都是某个变化引起的：更新、新软件、新手机、改了密码 |
| **O** Occurrence | 什么时候开始的，多久出现一次 | 区分一直存在的问题和偶发的问题 |
| **P** People & Places | 影响到哪些人、哪些设备、哪些地点 | 判断问题出在这台电脑，还是出在网络或服务器 |
| **E** Error | 报错的原文、错误代码 | 报错原文往往直接指向原因 |
| **I** Impact | 对工作有多大影响，有多急 | 决定处理的优先级，也让用户感到被重视 |
| **T** Tried | 已经试过什么 | 避免重复，也能从结果里得到线索 |

顺序不必照着字母来。一般先用一个开放问题了解现象（S），接着问报错（E）、时间（O）、范围（P），再问变化（C）和试过什么（T）。如果用户一开口就很着急，影响（I）要早点问。

## 每一方面怎么问

下面每一方面都给出基础、自然、得体三档说法。基础的最短最好说，自然的是同事之间最常用的，得体的适合写邮件或者对方是高管。

**S：具体是什么现象**

| 基础 | 自然 | 得体 |
|---|---|---|
| What happens? | What exactly happens when you open it? | Could you describe what you see when you open it? |

- 🔊 What exactly happens when you click Send?
- 🔊 What did you expect to happen?
- 🔊 Does it freeze, or does it close completely?

**C：最近有什么变化**

| 基础 | 自然 | 得体 |
|---|---|---|
| Anything new? | Has anything changed recently? | Have there been any changes to your setup recently? |

- 🔊 Has anything changed recently, like an update or a new app?
- 🔊 Did you get a new phone, or change your password lately?
- 🔊 Did your laptop restart for updates last night?

**O：什么时候开始，多久一次**

| 基础 | 自然 | 得体 |
|---|---|---|
| When did it start? | When did you first notice it? | Do you remember roughly when this started? |

- 🔊 Does it happen every time, or just sometimes?
- 🔊 Is it happening right now?
- 🔊 Can you make it happen again while I'm on the line?

**P：影响到哪些人、哪些设备、哪些地点**

| 基础 | 自然 | 得体 |
|---|---|---|
| Just you? | Is it just you, or is anyone else having the same problem? | Do you know if anyone else on your team is affected? |

- 🔊 Does it happen on your phone too, or just your laptop?
- 🔊 Is it all websites, or just one?
- 🔊 Are you at the office, at home, or somewhere else?
- 🔊 What status does your VPN app show right now?

**E：报错原文**

| 基础 | 自然 | 得体 |
|---|---|---|
| Any error? | What does the message say, exactly? | Could you send me a screenshot of the error message? |

- 🔊 Is there an error code, like a number at the end?
- 🔊 Could you read it to me word for word?
- 🔊 Can you send me a screenshot in Teams?

**I：影响和紧急程度**

| 基础 | 自然 | 得体 |
|---|---|---|
| Is it urgent? | How is this affecting your work right now? | Is there a deadline we should be working toward? |

- 🔊 Are you able to work in the meantime?
- 🔊 Is there a meeting or deadline coming up that this is blocking?
- 🔊 Is this stopping your whole team, or just you?

**T：已经试过什么**

| 基础 | 自然 | 得体 |
|---|---|---|
| What did you try? | What have you tried so far? | Have you had a chance to try anything yet? |

- 🔊 Did that make any difference?
- 🔊 When you restarted, did you use the Start menu, or just close the lid?

## 从宽到窄

问题的顺序最好从宽到窄，像一个漏斗：先问开放问题，让对方说；再缩小范围；然后用二选一、是非题确认细节；最后复述一遍。

比如用户说邮件有问题：

- 🔊 What's going on with your email?（1. 开放）
- 🔊 Is it sending or receiving that's the problem?（2. 缩小）
- 🔊 Is it all emails, or just the ones with attachments?（3. 二选一）
- 🔊 Is the attachment bigger than 20 MB?（4. 是非）
- 🔊 So regular emails go out fine, but the ones with big attachments get stuck, right?（5. 复述）

一开始就问很细的问题（"Is your mailbox over the quota?"），用户多半听不懂，也答不上来。从宽到窄，用户每一步都答得上来，你也一步步接近原因。

## 排除法：一次只换一个条件

一次换一个条件，可以看出问题在哪种情况下出现。问法很固定：**"Does it work if you…?"** 或者 **"What happens if you try it on…?"**

- 🔊 Does it work if you try a different browser?（比较浏览器）
- 🔊 Does it work on your phone?（比较设备）
- 🔊 If you're allowed to disconnect from the VPN, does the page load any faster without it?（公司允许时，用获准在 VPN 外访问的页面比较）
- 🔊 Can a colleague with access open the same file?（比较账号）
- 🔊 What happens if you try a different file?（比较文件）

每个回答都能帮你决定先查哪里。比如换个浏览器就好了，可以先查原来浏览器的设置、插件或登录状态。

## 用户的回答不一定准

用户不是故意骗你，但他们的描述常常不准确："I restarted it" 可能只是合上了盖子；"I tried everything" 可能只是点了两下。

碰到关键的信息，问得具体一点：

- 🔊 How long ago was that?
- 🔊 Did you restart from the Start menu, or did you close the lid?
- 🔊 Let's do it together, just to be sure.

第三句很好用：不用质疑对方，直接一起再做一遍。第 14 章会接着讲怎么让用户描述他看到的，而不是让他下判断。

## 跟我读

- 🔊 What exactly happens when you open it?
- 🔊 Has anything changed recently, like an update or a new app?
- 🔊 When did you first notice it?
- 🔊 Is it just you, or is anyone else having the same problem?
- 🔊 What does the message say, exactly?
- 🔊 How is this affecting your work right now?
- 🔊 What have you tried so far?
- 🔊 Does it work if you try a different browser?
- 🔊 Can a colleague open the same file?

## 练一练

**练习 1：归类。** 下面每个问题属于 SCOPE IT 的哪一项？

1. Did your laptop restart for updates last night?
2. Is there an error code?
3. Are you able to work in the meantime?
4. Does it happen on your phone too?
5. Did that make any difference?
6. Does it freeze, or does it close completely?
7. Is it happening right now?

<details markdown="1"><summary>看答案</summary>

1. C（变化）
2. E（报错）
3. I（影响）
4. P（范围）
5. T（已尝试）
6. S（现象）
7. O（时间）

</details>

**练习 2：从宽到窄问五个问题。** 用户说 "The printer's not working." 按"开放 → 缩小 → 二选一 → 是非 → 复述"问五个问题。

<details markdown="1"><summary>参考说法</summary>

1. What's going on with the printer?
2. Is it not printing at all, or is something wrong with the printouts?
3. Is it just your documents, or is nobody able to print?
4. Do you see your document in the print queue?
5. So nothing comes out, and it's only your documents, right?

</details>

**练习 3：用排除法。** 用户说 SharePoint 上的一个网页打不开。用 "Does it work if…?" 或类似的句型，问三个排除法的问题。

<details markdown="1"><summary>参考说法</summary>

- Does it work if you open it in a different browser?
- Does it work on your phone?
- Can someone else on your team open the same page?

</details>

**练习 4：下一个问什么？** 根据用户的回答，选一个最合适的下一个问题。

1. 用户："It started after the update last night." 下一个问什么？
2. 用户："My coworker has the same problem." 下一个问什么？
3. 用户："I already restarted it." 下一个问什么？

<details markdown="1"><summary>参考说法</summary>

1. 问范围：Is anyone else who got the update having the same problem? 或者问现象：What exactly happens now?
2. 继续问范围：Is it your whole team, or just the two of you? 这时问题可能不在电脑上，要考虑是不是更大范围的故障。
3. 确认细节：How long ago was that? 或者 Did you restart from the Start menu, or close the lid?

</details>

## 听一段对话

#### 对话：Excel 一打开文件就崩溃（电话）

> **Agent:** So what's going on with Excel?
> **User (Raj):** Every time I open the quarterly forecast file, Excel just crashes.
> **Agent:** Okay. What exactly happens? Does it freeze, or does it close completely?
> **User (Raj):** It freezes for a few seconds, then it closes. Then a box pops up.
> **Agent:** What does the box say, exactly?
> **User (Raj):** "Microsoft Excel has stopped working."
> **Agent:** Got it. When did it start?
> **User (Raj):** Yesterday afternoon.
> **Agent:** And is it just that one file, or does Excel crash with other files too?
> **User (Raj):** Just that one. Other files are fine.
> **Agent:** Okay. Can anyone else open that file?
> **User (Raj):** Actually, yeah. Priya opened it this morning, no problem.
> **Agent:** That's helpful. Has anything changed on your laptop since yesterday? Updates, new add-ins, anything like that?
> **User (Raj):** Hmm, I installed a reporting add-in yesterday. The finance team recommended it.
> **Agent:** That could be it. What have you tried so far?
> **User (Raj):** I restarted the laptop. Didn't help.
> **Agent:** Okay. And how urgent is this? Is there a deadline coming up?
> **User (Raj):** I need to send it to my director by three.
> **Agent:** Understood, let's get you sorted before then. So just to recap, only this one file crashes, Priya can open it fine, and it started after you installed the add-in, right?
> **User (Raj):** Yep, that's right.
> **Agent:** Okay, let's try opening Excel with the add-in turned off. I'll walk you through it.

点评：

- Alex 用了 SCOPE IT 的全部七项：现象（freeze or close）、报错（What does the box say）、时间（When did it start）、范围（just that one file? Can anyone else open it?）、变化（anything changed）、已尝试（What have you tried）、影响（Is there a deadline）。
- "Can anyone else open that file?" 是排除法。Priya 能打开，说明至少她的电脑和账号能访问这份文件。Raj 昨天装了插件，可以先比较他开着和关掉插件时的表现。
- 影响放在比较靠后的位置问，因为 Raj 一开始并没有表现得很着急。如果他一开口就说"我三点要交"，Alex 应该更早问。

## 常见错误

- **想到哪问到哪。** 问了十几个问题，还漏了最重要的。心里过一遍 SCOPE IT。
- **一个问题里塞好几个问题。** "When did it start and does it happen every time and did you restart?" 用户只会回答最后一个。一次问一个。
- **问题已经找到了，还机械地问完七项。** 清单是帮你不漏东西的，不是必须走完的流程。
- **忘了问影响。** 不知道有多急，就没法安排优先级。
- **用户说 "I tried everything" 就信了。** 具体问一句："What did you try?"

## 上班试试

把附录 B 的 SCOPE IT 速查卡打印出来，或者抄在便利贴上，贴在显示器旁边。今天每通电话结束后，在卡上勾一下问到了哪几项。几天后你会发现自己总是漏同一项，那一项就是接下来要练的。

## 记忆卡片

| 中文意思 | English | 对方可能的回答 |
|---|---|---|
| 您打开的时候具体会怎么样？（S） | What exactly happens when you open it? | It loads halfway and then freezes. |
| 是卡住不动，还是直接关掉了？（S） | Does it freeze, or does it close completely? | It closes completely. |
| 最近有什么变化吗，比如更新或者装了新软件？（C） | Has anything changed recently, like an update or a new app? | It updated last night. |
| 您第一次发现是什么时候？（O） | When did you first notice it? | Yesterday afternoon. |
| 能趁我还在线上，让它再出现一次吗？（O） | Can you make it happen again while I'm on the line? | Sure, opening it now. |
| 只有您这样，还是别人也遇到了？（P） | Is it just you, or is anyone else having the same problem? | My whole team has it. |
| 手机上也会这样吗，还是只有电脑？（P） | Does it happen on your phone too, or just your laptop? | Just the laptop. |
| 报错具体写的是什么？（E） | What does the message say, exactly? | "Microsoft Excel has stopped working." |
| 有没有错误代码，比如末尾的一串数字？（E） | Is there an error code, like a number at the end? | Yeah, 0x80070005. |
| 这件事现在对您的工作影响有多大？（I） | How is this affecting your work right now? | I can't send any emails. |
| 近期有没有会议或截止时间可能会受影响？（I） | Is there a meeting or deadline coming up that this is blocking? | I have a client call at two. |
| 您目前都试过什么了？（T） | What have you tried so far? | Restarting and clearing the cache. |
| 那样有没有什么变化？（T） | Did that make any difference? | Nope, same thing. |
| 换个浏览器能用吗？（排除法） | Does it work if you try a different browser? | Oh, it works in Edge. |
| 同事能打开同一个文件吗？（排除法） | Can a colleague open the same file? | Yeah, Priya opened it fine. |

## 小结

SCOPE IT 是一张排查清单：现象（S）、变化（C）、时间（O）、范围（P）、报错（E）、影响（I）、已尝试（T）。顺序可以灵活调整，也不必每次都问全。问的时候从宽到窄：先开放，再缩小，再用二选一和是非题确认，最后复述。排除法的问句是 "Does it work if you…?"，一次只换一个条件。用户说的关键信息要问具体，必要时一起再做一遍。
