在 OSPF 的基本工作过程中，使用 OSPF 相关分组的顺序是（B）。

A. Hello → DBD → LSU → LSR → LSAck

B. Hello → DBD → LSR → LSU → LSAck

C. Hello → LSU → DBD → LSAck → LSR

D. Hello → LSR → DBD → LSU → LSAck

解析：

问候Hello分组：用来建立和维护邻居关系。

数据库描述DBD分组：用来向邻居路由器给出自己的链路状态数据库LSDB中的所有链路状态项目的摘要信息。

链路状态请求LSR分组：用来向邻居路由器请求发送某些链路状态项目的详细信息。

链路状态更新LSU分组：各路由器洪泛发送封装有链路状态通告LSA的LSU分组，对整个系统更新链路状态。

链路状态确认LSAck分组：是对LSU分组的确认分组。

<div style="text-align: center;"><img src="imgs/img_in_image_box_428_181_822_442.jpg" alt="Image" width="46%" /></div>
