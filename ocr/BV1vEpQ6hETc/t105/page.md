UDP用户数据报的首部格式如下图所示：


<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="2">字节</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>源端口</td><td style='text-align: center; word-wrap: break-word;'>目的端口</td><td style='text-align: center; word-wrap: break-word;'>长度</td><td style='text-align: center; word-wrap: break-word;'>检验和</td></tr></table>

下面是以十六进制格式存储的一个UDP用户数据报P的首部（****表示检验和，本题并不关心）C00000350028****

则下列叙述正确的是（）。

I. P 的目的端口号为53

II. P 的数据载荷长度为 40B

III. P中封装有DNS相关报文

IV. P 是服务器发送给客户的

A. 仅II B. 仅I、III C. 仅II、IV D. 仅I、III、IV