下列项目不包含在OpenFlow1.0的流表中的是（A）。

I. 源MAC地址

II. VLAN ID

III. UDP端口号

IV. 生存时间（TTL）

A. 仅IV B. 仅I、IV C. I、II、III D. I、II、IV

解析：

在OpenFlow交换机中，既可以处理数据链路层的帧，也可以处理网际层的IP数据报，还可以处理运输层的TCP或UDP报文。


<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td colspan="3">OpenFlow1.0版本的流表</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>首部字段值</td><td style='text-align: center; word-wrap: break-word;'>计数器</td><td style='text-align: center; word-wrap: break-word;'>动作</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>首部字段值</td><td style='text-align: center; word-wrap: break-word;'>计数器</td><td style='text-align: center; word-wrap: break-word;'>动作</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>...</td><td style='text-align: center; word-wrap: break-word;'>...</td><td style='text-align: center; word-wrap: break-word;'>...</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>首部字段值</td><td style='text-align: center; word-wrap: break-word;'>计数器</td><td style='text-align: center; word-wrap: break-word;'>动作</td></tr></table>

<div style="text-align: center;">首部字段值字段包含11个项目涉及三个层次的首部</div>



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="2">入端口</td><td style='text-align: center; word-wrap: break-word;'>源MAC地址</td><td style='text-align: center; word-wrap: break-word;'>目的MAC地址</td><td style='text-align: center; word-wrap: break-word;'>类型</td><td style='text-align: center; word-wrap: break-word;'>ID</td><td style='text-align: center; word-wrap: break-word;'>优先级</td><td style='text-align: center; word-wrap: break-word;'>源IP地址</td><td style='text-align: center; word-wrap: break-word;'>目的IP地址</td><td style='text-align: center; word-wrap: break-word;'>协议</td><td style='text-align: center; word-wrap: break-word;'>服务类型</td><td style='text-align: center; word-wrap: break-word;'>源端口</td><td style='text-align: center; word-wrap: break-word;'>目的端口</td></tr><tr><td colspan="3">以太网</td><td colspan="2">VLAN</td><td colspan="4">IP</td><td colspan="2">TCP/UDP</td></tr><tr><td style='text-align: center; word-wrap: break-word;'></td><td colspan="5">数据链路层</td><td colspan="4">网际层</td><td colspan="2">运输层</td></tr></table>

免费资源·禁止商用