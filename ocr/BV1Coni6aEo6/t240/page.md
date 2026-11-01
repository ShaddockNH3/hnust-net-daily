假设主机A和主机B之间通过一段链路连接，链路带宽为10Mb/s，A的网卡速率为1000Mb/s，主机B的网卡速率为100Mb/s，A给B发送10MB数据，若发送时延等于信号在该链路上的传播时延的2倍，则该链路的往返时延带宽积是（D）。（注： $ M=10^{6} $）

A. 0.8Mb B. 8Mb C. 40Mb D. 80Mb

解析：

 $$ \begin{aligned} 主机 A 给主机 B 发送数据的最高理论速率 &=\min(A 的网卡速率 ,A 与 B 之间的链路带宽 ,B 的网卡速率 )\\&=\min(1000Mb/s,10Mb/s,100Mb/s)=10Mb/s\\&\quad 短板 \end{aligned} $$ 

主机A给主机B发送10MB数据所需的发送时延= $ \frac{10MB}{10Mb/s} = \frac{8b}{b/s} = 8s $ 分子分母中的M可以直接约掉的原因是：题目给定 $ M = 10^6 $

 $$ \begin{aligned}& 链路的往返时延带宽积 = 往返传播时延 \times 链路带宽 \\& 题目给定 ,A 的发送时延等于信号在该链路上的传播时延的 2 倍 \begin{aligned}\\ &\xrightarrow{ 往返时延带宽积 }=8s\times10Mb/s=80Mb\\ &\end{aligned}\\ \end{aligned} $$ 