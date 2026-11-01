解析：本题的答案是选项C。

题目给定数据帧和确认帧的长度均为128B，因此将它们各自的发送时延都记为 $ T_{D} $。

<div style="text-align: center;"><img src="imgs/img_in_image_box_2_97_842_398.jpg" alt="Image" width="98%" /></div>


对于GBN协议，帧序号的比特数n与发送窗口的尺寸 $ W_{T} $的关系： $ W_{T} \leq 2^{n} - 1 $。

 $$ W_{T}=\left|\frac{T_{D}+RTT+T_{D}}{T_{D}}\right|=\left|2+\frac{RTT}{T_{D}}\right|=\left|2+\frac{480ms}{\frac{128B}{16kb/s}}\right|=10\frac{ 代入 }{ 閣 }\quad 解得 ,n\geq4 $$ 

免费资源·禁止商用