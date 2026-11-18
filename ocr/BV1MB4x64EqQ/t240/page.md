下列计时器中，仅在TCP连接释放阶段启用的是（D）。

A. 重传计时器（Retransmission Timer）

B. 持续计时器（Persist Timer）

C. 保活计时器（Keep-Alive Timer）

D. 时间等待计时器（TIME-WAIT Timer）

解析：


<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>名称</td><td style='text-align: center; word-wrap: break-word;'>主要功能</td><td style='text-align: center; word-wrap: break-word;'>启动条件</td><td style='text-align: center; word-wrap: break-word;'>超时处理</td><td style='text-align: center; word-wrap: break-word;'>超时值</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>重传计时器</td><td style='text-align: center; word-wrap: break-word;'>检测数据报文段的丢失，确保可靠传输</td><td style='text-align: center; word-wrap: break-word;'>发送完数据报文段后</td><td style='text-align: center; word-wrap: break-word;'>重传触发超时的报文段</td><td style='text-align: center; word-wrap: break-word;'>动态计算，即每测得一个往返时间RTT样本就按计算公式计算一次</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>持续计时器</td><td style='text-align: center; word-wrap: break-word;'>避免因零窗口报文段引起的双方互等的死锁局面</td><td style='text-align: center; word-wrap: break-word;'>收到对方的零窗口报文段</td><td style='text-align: center; word-wrap: break-word;'>发送零窗口探测报文段查询对方接收窗口大小</td><td style='text-align: center; word-wrap: break-word;'>一般为5到60秒（指数退避）</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>保活计时器</td><td style='text-align: center; word-wrap: break-word;'>检测TCP连接的存活状态</td><td style='text-align: center; word-wrap: break-word;'>TCP连接长期空闲（默认2小时）</td><td style='text-align: center; word-wrap: break-word;'>发送探测报文段，确认对方是否在线</td><td style='text-align: center; word-wrap: break-word;'>默认2小时，可配置</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>时间等待计时器</td><td style='text-align: center; word-wrap: break-word;'>确保被动关闭方能够收到最后一个确认报文段而进入CLOSED状态</td><td style='text-align: center; word-wrap: break-word;'>主动关闭方收到对方发送的FIN报文段，并发送出对应的确认报文段时，进入TIME-WAIT状态并启动</td><td style='text-align: center; word-wrap: break-word;'>进入CLOSED状态</td><td style='text-align: center; word-wrap: break-word;'>2MSL（MSL为30秒到2分钟）</td></tr></table>

免费资源·禁止商用

平均解题时间为2分钟，之后给出解析