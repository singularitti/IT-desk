# 第 18 章　向同事和二线提问

在服务台，你不只是回答用户的问题，也经常要向别人提问：问二线工程师这个报错见没见过，问网络组能不能看一下，问组长这三个工单先处理哪个。

向同事提问和问用户不太一样。工程师懂技术，但很忙，最怕收到一条只写着 "Can you help me?" 的消息，还得反过来问你一堆问题。所以问同事之前，先把情况说清楚，再问一个明确的问题。

这一章的对话里，Alex 问的是同事，不是用户。为了统一格式，同事的台词仍然写成 User 加名字。

## 升级之前，先把情况说清楚

把工单转给二线，或者在 Teams 里找工程师帮忙，消息里最好包含这几样：

1. 问题是什么，一句话说清
2. 影响了谁、多少人
3. 从什么时候开始
4. 你已经试过什么，结果如何
5. 你需要对方做什么
6. 有多急

这其实就是第 13 章的 SCOPE IT，换了一个方向用：之前是你问用户，现在是你把答案整理好交给同事。

一条升级消息的例子：

> Hi Sam, could you take a look at INC0012345 when you get a chance?
>
> User hasn't been able to connect to the VPN since this morning. Error: "Certificate expired." It's just her so far. I've restarted the VPN client and reinstalled it, same error. Her laptop shows the right date and time.
>
> Is this something your team can renew remotely? She has a client call at 2, so sooner is better.

最后一句才是真正的问题："Is this something your team can renew remotely?" 前面的信息让对方不用再追问，直接就能判断。

## 向工程师提技术问题

- 🔊 Have you seen this error before?
- 🔊 Is there a known issue with the VPN today?
- 🔊 Is this expected behavior, or is something wrong?
- 🔊 What would you check next?
- 🔊 Is there a workaround I can give the user in the meantime?
- 🔊 Do you need anything else from me or the user?
- 🔊 What's a realistic time frame I can give the user?

第五句和第七句是最容易忘、又最有用的两句。用户最关心的是"现在怎么办"和"要等多久"，从工程师那里问到答案，你就能给用户一个交代。

不知道该找谁的时候：

- 🔊 Any idea who owns the printing system?
- 🔊 Who's the best person to ask about SharePoint permissions?
- 🔊 Is this something your team handles, or should I send it somewhere else?

## 交接

换班或者把工单交给同事时：

- 🔊 Do you have a minute for a quick handover?
- 🔊 Can I hand this one over to you?
- 🔊 Is there anything else you need to know before I go?

## 问组长和同事：优先级和做法

- 🔊 I've got three urgent tickets in the queue. Which one should I tackle first?
- 🔊 Should I escalate this, or keep working on it a bit longer?
- 🔊 Do you want me to loop you in on tickets like this?
- 🔊 Is it okay if I follow up with the user tomorrow instead? I'm waiting on the network team.

"loop you in" 的意思是"让你也知道、把你也加进来"，职场上很常用。

## 在 Teams 里问同事

和第 16 章讲的一样：第一条消息就把事情说清楚，不要只发 "Hi"。另外几个小习惯：

- 不急的事，说一句 **"No rush"** 或 **"When you get a sec"**，对方会觉得很体贴。
- 对方一直没回，过半天可以说 **"Just bumping this in case it got buried."**（顶一下，怕被刷下去了）。
- 对方帮了忙，回一句 **"Thanks, that did it!"**，让他知道问题解决了。

## 跟我读

- 🔊 Could you take a look at this ticket when you get a chance?
- 🔊 Have you seen this error before?
- 🔊 Is there a known issue with the VPN today?
- 🔊 Is this expected behavior, or is something wrong?
- 🔊 What would you check next?
- 🔊 Is there a workaround I can give the user in the meantime?
- 🔊 What's a realistic time frame I can give the user?
- 🔊 Any idea who owns the printing system?
- 🔊 Is this something your team handles, or should I send it somewhere else?
- 🔊 Do you have a minute for a quick handover?
- 🔊 I've got three urgent tickets in the queue. Which one should I tackle first?
- 🔊 Should I escalate this, or keep working on it a bit longer?
- 🔊 Do you want me to loop you in on tickets like this?

## 练一练

**练习 1：把含糊的求助改清楚。** 下面这条 Teams 消息太含糊了，按"问题、影响、时间、试过什么、需要什么、多急"改写。

> Hi, can you help me with a ticket? The user's Outlook is broken.

<details markdown="1"><summary>参考写法</summary>

> Hi Priya, could you take a look at INC0018872 when you get a sec?
>
> User's Outlook has been crashing on startup since this morning. It's just him. Safe mode opens fine. I've run the repair tool and recreated his profile, same result.
>
> Have you seen this before? He can use Outlook on the web for now, so no rush.

</details>

**练习 2：问工程师。** 二线工程师说要明天才能处理。你想问两件事：现在有没有临时办法给用户；大概要多久。

<details markdown="1"><summary>参考说法</summary>

- Is there a workaround I can give the user in the meantime?
- What's a realistic time frame I can give the user?

</details>

**练习 3：问组长。** 你手上有一个高管的打印机问题和一个十人受影响的共享盘问题，不知道先处理哪个。

<details markdown="1"><summary>参考说法</summary>

I've got two urgent ones: an exec's printer issue and a shared drive issue that's affecting about ten people. Which one should I tackle first?

</details>

## 听一段对话

#### 对话：问二线工程师（Teams 语音）

> **Agent:** Hey Sam, do you have a minute? It's about the VPN ticket I sent over.
> **User (Sam):** Sure, the certificate one?
> **Agent:** Yeah. Have you seen this error before?
> **User (Sam):** A few times. Usually her laptop just didn't pick up the new certificate after the last update.
> **Agent:** Okay. Is that something your team can push remotely?
> **User (Sam):** Yep, but it needs a restart on her end.
> **Agent:** Got it. Is there a workaround I can give her in the meantime? She has a client call at two.
> **User (Sam):** She can use Outlook and Teams on the web without the VPN. It's just the shared drive she won't have.
> **Agent:** That should work. What's a realistic time frame I can give her for the fix?
> **User (Sam):** I can push it in the next half hour.
> **Agent:** Perfect. Do you need anything else from me or the user?
> **User (Sam):** Just have her restart once she gets my message.
> **Agent:** Will do. Thanks, Sam.

点评：

- Alex 一开口就说明是哪件事（"about the VPN ticket I sent over"），Sam 马上就对上了。
- "Is there a workaround I can give her in the meantime?" 和 "What's a realistic time frame…?" 这两个问题，让 Alex 回去能给用户一个完整的答复：现在先用网页版，半小时内修好。
- 最后 "Do you need anything else from me or the user?" 避免了来回扯皮。

## 常见错误

- **只发一句 "Can you help me?"** 对方得反过来问你一堆问题。先把情况说清楚。
- **只写 "Please check."** 不说明你试过什么，对方只好从头查一遍。
- **什么都标 "ASAP"。** 真正着急时，说清楚为什么急，比如 "She has a client call at 2."
- **问完不说结果。** 问题解决了，回一句 "Thanks, that did it!"

## 上班试试

今天第一次把工单转给二线时，按"问题、影响、时间、试过什么、需要什么、多急"写升级说明，最后用一个明确的问题结尾。

## 记忆卡片

| 中文意思 | English | 对方可能的回答 |
|---|---|---|
| 你有空的时候能帮我看一下这个工单吗？ | Could you take a look at this ticket when you get a chance? | Sure, I'll check it after lunch. |
| 你以前见过这个报错吗？ | Have you seen this error before? | A few times, yeah. |
| VPN 今天有已知的问题吗？ | Is there a known issue with the VPN today? | Not that I know of. |
| 这是正常现象，还是出了问题？ | Is this expected behavior, or is something wrong? | That's expected after the update. |
| 下一步你会查什么？ | What would you check next? | I'd look at the event logs. |
| 这段时间有没有临时办法可以给用户？ | Is there a workaround I can give the user in the meantime? | She can use the web version. |
| 我可以跟用户说大概要多久？ | What's a realistic time frame I can give the user? | Probably by end of day. |
| 你知道打印系统是谁负责的吗？ | Any idea who owns the printing system? | That's the facilities IT team. |
| 这是你们组管的吗，还是我该转给别的组？ | Is this something your team handles, or should I send it somewhere else? | Send it to the network team. |
| 有空做个简单的交接吗？ | Do you have a minute for a quick handover? | Yep, go ahead. |
| 队列里有三个紧急工单，我先处理哪个？ | I've got three urgent tickets in the queue. Which one should I tackle first? | Start with the outage one. |
| 我是该升级，还是再处理一会儿？ | Should I escalate this, or keep working on it a bit longer? | Give it ten more minutes, then escalate. |
| 这类工单要不要也抄送你？ | Do you want me to loop you in on tickets like this? | Yes, please. |

## 小结

向同事和二线提问，先把情况说清楚：问题、影响、时间、试过什么、需要什么、多急，然后用一个明确的问题结尾。问工程师时别忘了两句：有没有临时办法，大概要多久。不知道该找谁就问 "Any idea who owns…?"。Teams 里第一条消息就说清来意，不急就说 "No rush"，问题解决了说一声谢谢。
