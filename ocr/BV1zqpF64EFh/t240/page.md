解析 发送窗口记为W

 $$ T_{d} $$ 

<div style="text-align: center;"><img src="imgs/img_in_image_box_24_82_501_229.jpg" alt="Image" width="55%" /></div>


信号的单程传播时延记为 $ \tau $

连续ARQ（GBN和SR）的信道利用率U的计算公式（确认帧ACK长度、处理时延、排队时延均忽略）

 $$ U=\min\left(1,\ \frac{\boldsymbol{W}\cdot\boldsymbol{T}_{d}}{\boldsymbol{T}_{d}+2\tau}\right)=\min\left(1,\ \frac{\boldsymbol{W}}{1+2\frac{\tau}{\boldsymbol{T}_{d}}}\right) $$ 

 $$  时延带宽积 = 传播时延 \tau\times 带宽 C\quad\Longleftrightarrow\quad 带宽 C=96kb\div12ms=8Mb/s $$ 

1个数据帧的发送时延 $ T_{d}= $ 数据帧长度 ÷ 带宽 $ C=1000B\div8Mb/s=8000b\div8Mb/s=1ms $

 $$ \frac{\tau}{T_{d}}=12ms\div1ms=12 $$ 

GBN的发送窗口最大值 $ W_{GBN}=2^{5}-1=31 $

SR的发送窗口最大值 $ W_{SR}=2^{5-1}=16 $

 $$ U_{GBN}=\min\left(1,\ \frac{W_{GBN}}{1+2\frac{\tau}{T_{d}}}\right)=\min\left(1,\ \frac{31}{1+2\times12}\right)=100\%\qquad\quad U_{SR}=\min\left(1,\ \frac{W_{SR}}{1+2\frac{\tau}{T_{d}}}\right)=\min\left(1,\ \frac{16}{1+2\times12}\right)=64\% $$ 

本题答案：B