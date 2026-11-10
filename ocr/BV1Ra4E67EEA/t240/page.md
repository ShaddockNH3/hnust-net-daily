假设某个总线型以太网中仅有两台主机，它们同时发送数据，产生了碰撞，则第11次重传失败的概率是（C）。

A. 0 B.  $ (0.25)^{11} $ C.  $ (0.5)^{10} $ D. 1

解析：

■ 共享总线以太网中正在发送帧的站点一边发送帧一边检测碰撞，当检测到碰撞时就立即停止发送，退避一段随机时间后再进行重传。共享总线以太网中的各站点采用截断二进制指数退避算法来选择退避的随机时间，具体如下：

① 基本退避时间：将争用期 $ 2\tau $作为基本退避时间，即发送512比特所需时间。对于10Mb/s共享总线以太网就是51.2μs。

② 随机数r的选择：随机数是从离散的整数集合 $ \{0,1,\cdots,(2^k-1)\} $中随机取出的一个数。其中，k从重传次数和10中取小者，即 $ k=\min(\text{重传次数},10) $，这也是该算法名称中“截断”二字的含义。

③ 退避时间：基本退避时间 $ 2\tau \times $随机数 $ r $。


<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>重传次数</td><td style='text-align: center; word-wrap: break-word;'>k</td><td style='text-align: center; word-wrap: break-word;'>离散的整数集合 $ \{0,1,\cdots,(2^k-1)\} $</td><td style='text-align: center; word-wrap: break-word;'>可能的退避时间</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>$ \{0,1\} $</td><td style='text-align: center; word-wrap: break-word;'>$ \{0 \times 2\tau,1 \times 2\tau\} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>$ \{0,1,2,3\} $</td><td style='text-align: center; word-wrap: break-word;'>$ \{0 \times 2\tau,1 \times 2\tau,2 \times 2\tau,3 \times 2\tau\} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>$ \{0,1,2,3,4,\cdots,1023\} $</td><td style='text-align: center; word-wrap: break-word;'>$ \{0 \times 2\tau,1 \times 2\tau,2 \times 2\tau,3 \times 2\tau,4 \times 2\tau,\cdots,1023 \times 2\tau\} $</td></tr></table>

<div style="text-align: center;">共1024个可能的退避时间</div>


两台主机独立随机选择退避时间，重传失败（即再次碰撞）的概率：两台主机选择相同退避时隙的概率。

由于选择是均匀随机的，该概率为 $ \frac{1}{1024} = (\frac{1}{2})^{10} = (0.5)^{10} $。