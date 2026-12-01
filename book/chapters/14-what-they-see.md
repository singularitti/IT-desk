# 第 14 章　让用户描述他看到的

"Are you connected to the VPN?" "Yes." 十分钟以后你发现，他根本没连上，只是打开了 VPN 软件而已。

打开 VPN 软件和连上 VPN 容易弄混。可以请用户打开 VPN 软件，直接把显示的状态念给你听，比如 "Connected" 或 "Disconnected"。

这一章讲怎么把问题问成用户看得见、答得准的样子，以及怎么一步步带着用户操作。

## 问他看到了什么，别让他下判断

| 需要判断的问题 | 改成问他看到了什么 |
|---|---|
| Are you connected to the VPN? | What status does your VPN app show right now? |
| Is the cable plugged in properly? | Can you follow the cable from the back of the monitor and tell me where it ends up? |
| Are you on the latest version? | In classic Outlook, can you click File, then Office Account, and read me the version number? |
| Is your laptop charging? | Is there a little light on the side of the laptop? What color is it? |
| Did it install correctly? | Do you see the app's icon on your Start menu now? |

左边的问题，用户只能回答 yes 或 no，而且答案取决于他懂多少。右边的问题，用户只需要看和读，你拿到的是事实，自己来下判断。

## 屏幕上的东西怎么说

要让用户找到某个东西，得先用他听得懂的话告诉他在哪儿。很多 IT 词汇用户并不熟悉，比如 system tray、taskbar、hamburger menu。用位置和样子来描述，最保险。

**位置**

- 🔊 the top-left corner of the screen（屏幕左上角）
- 🔊 the bottom-right corner, next to the clock（右下角，时钟旁边）
- 🔊 the bar along the bottom of the screen（屏幕底部那一条，也就是任务栏）
- 🔊 just under the address bar（地址栏下面）

**样子**

- 🔊 the Windows icon, the four little squares（Windows 图标，四个小方块）
- 🔊 the little gear icon（齿轮图标）
- 🔊 the three dots in the top-right corner（右上角的三个点）
- 🔊 the three lines, like a little menu（三条横线的菜单图标）
- 🔊 the little arrow pointing up（向上的小箭头）
- 🔊 a pop-up window（弹出的窗口）
- 🔊 the switch that turns blue when it's on（打开后会变蓝的开关）

先问对方看不看得到，再让他操作：

- 🔊 Do you see a little gear icon in the top-right corner?
- 🔊 Great. Can you click on it?

更完整的说法在附录 E。

## 一步一步带着做

指导用户操作时，最常见的错误是一口气说好几步：`Open Settings, go to Network, click VPN, and turn it off and on again.` 用户只记得住第一步，后面全乱了。

**一次只说一步，等对方做完再说下一步：**

- 🔊 First, can you click the Windows icon at the bottom of the screen?
- 🔊 Let me know when you see the menu.
- 🔊 Now, can you type "VPN" into the search bar?
- 🔊 What do you see now?

**提前告诉对方会看到什么，方便他确认自己没走错：**

- 🔊 You should see a blue button that says "Connect."
- 🔊 A window will pop up asking for your email.

**对方找不到、或者走错了的时候，别着急，退回一步：**

- 🔊 No worries. Let's go back a step. What's on your screen right now?
- 🔊 Are you seeing the same thing I'm describing?

## 请对方读给你听

报错信息、版本号、电脑名称，这些都请用户原样读出来，不要让他转述：

- 🔊 Can you read me exactly what it says?
- 🔊 What's the first word on the button?
- 🔊 Is there anything written under the title, in smaller letters?

内容太长，或者用户读起来吃力时，请他截图：

- 🔊 It might be easier to send me a screenshot. Can you press the Windows key, Shift, and S at the same time?
- 🔊 Capture just the error message. Please hide any sensitive information before pasting it into our Teams chat.

## 远程连接前先征得同意

远程连接到别人的电脑，等于进了别人的办公桌。每一步都应该先说清楚、先问一句：

- 🔊 Is it okay if I connect to your computer remotely?
- 🔊 You'll see a pop-up asking for permission. Can you click "Allow"?
- 🔊 If you have anything personal open, feel free to close it first.
- 🔊 I'm going to take control of your mouse for a minute. Is that okay?
- 🔊 I'll pause screen sharing while you sign in. Let me know when you're done.
- 🔊 Okay, I'm all done. I've disconnected now.

用户要输密码或验证码时，先暂停屏幕共享或断开远程会话，让用户自己操作。

最后一句也很重要：结束时告诉对方你已经断开了，他会更放心。

## 永远不问的东西

不管在什么情况下，IT 都不应该知道用户的密码，也不应该让用户念验证码。用户主动要告诉你时，要拦住：

- 🔊 Please don't tell me your password. Just type it in yourself.
- 🔊 You don't need to read me the code. Just enter it on your screen.
- 🔊 Just so you know, IT will never ask you for your password or your codes.

最后一句可以在合适的时候顺便提一下。骗子经常冒充 IT 打电话要验证码，用户多听几次，就不容易上当。第 24 章会详细讲安全事件。

## 对方说"做过了"，但你不太确定

用户说 "I already restarted" 或者 "I cleared the cache"，你不确定是不是真做了、做对了。直接质疑会让人不舒服，可以这样问：

- 🔊 How long ago was that?
- 🔊 What did the screen look like after you clicked it?
- 🔊 Let's do it together, just to be sure.

"Let's do it together" 是个好办法：不说谁对谁错，你们一起再做一遍，结果就清楚了。

## 跟我读

- 🔊 Next to the clock, do you see a little icon with a lock on it?
- 🔊 Can you follow the cable from the back of the monitor and tell me where it ends up?
- 🔊 In classic Outlook, can you click File, then Office Account, and read me the version number?
- 🔊 Do you see a little gear icon in the top-right corner?
- 🔊 First, can you click the Windows icon at the bottom of the screen?
- 🔊 Let me know when you see the menu.
- 🔊 What do you see now?
- 🔊 You should see a blue button that says "Connect."
- 🔊 No worries. Let's go back a step. What's on your screen right now?
- 🔊 Can you read me exactly what it says?
- 🔊 Can you press the Windows key, Shift, and S at the same time?
- 🔊 Please don't tell me your password. Just type it in yourself.
- 🔊 Let's do it together, just to be sure.

## 练一练

**练习 1：把判断改成看到的。** 改写下面的问题，让用户只需要看、读或描述。

1. Is your Wi-Fi on?
2. Is OneDrive syncing?
3. Is the printer online?
4. Did the update finish?

<details markdown="1"><summary>参考说法</summary>

1. In the bottom-right corner, next to the clock, what does the Wi-Fi icon look like? Is there a little X or a globe on it?
2. Can you click the OneDrive cloud next to the clock? What status does it show?
3. Is there any light on the front of the printer? What color is it, and is it blinking?
4. If you click the Windows icon, then the power icon, does it say "Update and restart," or just "Restart"?

</details>

**练习 2：一步一步说。** 下面是一句一口气说完的操作指示，拆成一次一步，每步后面加一句确认。

> Open classic Outlook, click File, choose Account Settings, then Account Settings again. Select your account and click Repair if you see it.

<details markdown="1"><summary>参考说法</summary>

- First, can you open classic Outlook for me? Let me know when it's open.
- Great. Do you see "File" in the top-left corner? Can you click on it?
- Now do you see the "Account Settings" button? Can you click it?
- In the menu, click "Account Settings" again. Do you see your email address in the window?
- Select your email address. Do you see a "Repair" button? If so, could you click it?
- What do you see now?

经典版 Outlook 的某些账号或配置不会显示 "Repair"。

</details>

**练习 3：拦住要说密码的用户。** 用户说："Okay, my password is…" 你该怎么说？再加一句提醒。

<details markdown="1"><summary>参考说法</summary>

Please don't tell me your password. Just type it in yourself. And just so you know, IT will never ask you for it.

</details>

## 听一段对话

#### 对话：带用户重连 VPN（电话）

> **Agent:** Okay, Tom, let's check the VPN together. In the bottom-right corner of your screen, next to the clock, do you see a little icon with a lock on it?
> **User (Tom):** Um, I see a bunch of icons. There's a speaker, Wi-Fi, a battery…
> **Agent:** No worries. Do you see a little arrow pointing up, just to the left of those?
> **User (Tom):** Yeah, the little arrow.
> **Agent:** Can you click on it for me?
> **User (Tom):** Okay, more icons popped up.
> **Agent:** Great. Is there one that looks like a globe or a shield?
> **User (Tom):** Yeah, a gray shield.
> **Agent:** Can you hover over it? Does it show the name of our VPN app?
> **User (Tom):** Yeah, that's the one.
> **Agent:** Go ahead and open it. What status does it show?
> **User (Tom):** It opened a little window. It says "Disconnected."
> **Agent:** Okay, that explains it. You should see a blue button that says "Connect." Can you click that?
> **User (Tom):** Done. Now it's asking for my password.
> **Agent:** Go ahead and type it in yourself. You don't need to tell me.
> **User (Tom):** Okay… now it says "Connected," and the shield turned green.
> **Agent:** That's what we want. Can you try opening the shared drive again?

点评：

- Alex 请 Tom 先核对图标对应的软件，再念出 VPN 软件里显示的状态："Disconnected"。
- Alex 每次只说一步，每一步都等 Tom 回应。
- "You should see a blue button that says 'Connect.'" 提前告诉对方会看到什么，Tom 很容易就找到了。
- 要输入密码时，Alex 明确说 "type it in yourself. You don't need to tell me."

## 常见错误

- **用 IT 术语描述位置。** "Open your system tray." 很多用户听不懂。说 "the little arrow next to the clock"。
- **一口气说好几步。** 一次一步，等对方回应。
- **问 `Do you understand?`** 听起来像在考对方。改成 "What do you see now?" 或者 "Are you seeing the same thing I'm describing?"
- **用户说"做过了"，就直接质疑 "Are you sure?"** 改成 "Let's do it together, just to be sure."
- **让用户把密码或验证码念给你。** 任何时候都不要。

## 上班试试

今天每次需要确认用户电脑的状态，都至少改一个问题，从"需要判断"改成"让用户说他看到的"。远程连接时，每一步之前都说一句你要做什么。

## 记忆卡片

| 中文意思 | English | 对方可能的回答 |
|---|---|---|
| 时钟旁边有没有一个带小锁的图标？ | Next to the clock, do you see a little icon with a lock on it? | Yeah, there's a gray one. |
| 能顺着显示器后面的线看看它接到哪儿了吗？ | Can you follow the cable from the back of the monitor and tell me where it ends up? | It goes into the dock. |
| 能在经典版 Outlook 里点"文件"，再点"Office 帐户"，把版本号念给我吗？ | In classic Outlook, can you click File, then Office Account, and read me the version number? | It says Version 2410. |
| 右上角有没有一个小齿轮图标？ | Do you see a little gear icon in the top-right corner? | Yes, I see it. |
| 先点一下屏幕底部的 Windows 图标好吗？ | First, can you click the Windows icon at the bottom of the screen? | Okay, the menu's open. |
| 看到菜单了就告诉我。 | Let me know when you see the menu. | Okay, I see it. |
| 您现在看到的是什么？ | What do you see now? | A window with a blue button. |
| 您应该能看到一个写着"Connect"的蓝色按钮。 | You should see a blue button that says "Connect." | Got it, clicking it now. |
| 没关系，我们退回一步。您屏幕上现在是什么？ | No worries. Let's go back a step. What's on your screen right now? | Just my desktop. |
| 能把上面写的原样念给我吗？ | Can you read me exactly what it says? | "Your session has expired." |
| 能同时按 Windows 键、Shift 和 S 吗？ | Can you press the Windows key, Shift, and S at the same time? | Okay, the screen went gray. |
| 我远程连一下您的电脑，可以吗？ | Is it okay if I connect to your computer remotely? | Sure, go ahead. |
| 请别把密码告诉我，您自己输入就行。 | Please don't tell me your password. Just type it in yourself. | Oh, okay. |
| 我们一起再做一遍，保险一点。 | Let's do it together, just to be sure. | Sure, let's do it. |

## 小结

需要判断的问题，用户常常答不准；改成问他看到了什么、请他读给你听，你拿到的就是事实。描述位置和样子，别用 IT 术语。指导操作时一次只说一步，提前告诉对方会看到什么，对方迷路了就退回一步。远程连接前先征得同意，结束时告诉对方你已经断开。永远不问密码和验证码。用户说"做过了"但你不确定时，就一起再做一遍。
