解析：本题答案为选项D

报文长度记为 $ M_{L} $，分组的数据载荷长度记为 $ P_{L} $、首部长度记为 $ H_{L} $，数据发送速率记为C，总时延记为D。根据题意，可列出下式：

不理解该公式的同学，请回忆分组交换的“类流水线式传输”示意图

 $$  D=\overbrace{\frac{P_{L}+H_{L}}{C}\cdot\left[\frac{M_{L}}{P_{L}}\right]}^{ 1 个分组的发送时延 }\overbrace{\begin{array}{c}+\left[\frac{P_{L}+H_{L}}{C}\right]+\left[\frac{1 个分组的发送时延 }{1 个分组的发送时延 }\right]}^{ 1 个分组的将报文构成成这么多分组 }\times\overbrace{\left(3-1\right)}^{3 段链路则有 2 个路由器转发 }=\frac{(P_{L}+H_{L})(M_{L}+2P_{L})}{C P_{L}} $$ 

将上式转换为该式：

 $$  D=\frac{1}{C}(M_{L}+2H_{L}+2P_{L}+\frac{M_{L}H_{L}}{P_{L}})\quad\begin{aligned}& 由于 C\text{、}M_{L}\text{、}H_{L} 均为常数 , 为使 D 最小 ,\\& 就是使 2P_{L}+\frac{M_{L}H_{L}}{P_{L}} 最小。\end{aligned}\\  常数 \quad\begin{aligned}& 随 P_{L} 变化 \end{aligned} $$ 

由于$2P_L$与$\frac{M_L H_L}{P_L}$都是正数，且二者乘积为常数$2M_L H_L$，因此可利用均值不等式求$2P_L + \frac{M_L H_L}{P_L}$的最小值（而不用求导）

 $$ 2P_{L}+\frac{M_{L}H_{L}}{P_{L}}\geq2\sqrt{2P_{L}\cdot\frac{M_{L}H_{L}}{P_{L}}}=2\sqrt{2M_{L}H_{L}}\qquad\quad 取到最小值的条件：2P_{L}=\frac{M_{L}H_{L}}{P_{L}}\quad\Longleftrightarrow\quad P_{L}=\sqrt{\frac{M_{L}H_{L}}{2}} $$ 

将题目给定的 $ H_L = 64 $和 $ M_L = 8 \times 2^{20} $代入 $ P_L = \sqrt{\frac{M_L H_L}{2}} $，可得 $ P_L = 16384 $