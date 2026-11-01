路由器RO的路由表如下表所示：


<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>目的网络</td><td style='text-align: center; word-wrap: break-word;'>子网掩码</td><td style='text-align: center; word-wrap: break-word;'>下一跳</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.0.0.0</td><td style='text-align: center; word-wrap: break-word;'>0.0.0.0</td><td style='text-align: center; word-wrap: break-word;'>R5</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>172.16.0.0</td><td style='text-align: center; word-wrap: break-word;'>255.255.0.0</td><td style='text-align: center; word-wrap: break-word;'>R1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>172.16.5.0</td><td style='text-align: center; word-wrap: break-word;'>255.255.255.0</td><td style='text-align: center; word-wrap: break-word;'>R2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>172.16.5.128</td><td style='text-align: center; word-wrap: break-word;'>255.255.255.128</td><td style='text-align: center; word-wrap: break-word;'>R3</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>172.16.5.33</td><td style='text-align: center; word-wrap: break-word;'>255.255.255.255</td><td style='text-align: center; word-wrap: break-word;'>R4</td></tr></table>

从匹配的路由条目里选择网络前缀最长的匹配条目

默认路由，网络前缀长度为0，匹配优先级最低，匹配

网络前缀长度为16，匹配

网络前缀长度为24，匹配

网络前缀长度为25，匹配

特定主机路由，网络前缀长度为32，匹配优先级最高

R0正确收到一个目的IP地址为172.16.5.200的IP数据报，则R0转发该数据报的下一跳是（B）。

A. R2 B. R3 C. R4 D. R5

## 解析

路由器转发IP数据报：

① 将IP数据报的目的IP地址与路由表中每个路由条目中的子网掩码进行按位与运算。

② 凡是“按位与运算的结果 = 该路由条目中的目的网络地址”的都算匹配。

③ 在所有匹配的路由条目里选择网络前缀最长（通过子网掩码可以看出）的那条。这就是所谓的最长前缀匹配：网络前缀越长，则地址块越小（地址越具体），因此匹配优先级越高。