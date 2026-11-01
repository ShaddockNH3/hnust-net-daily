解析：本题的答案是选项C。

选项A的叙述正确。TCP “三报文握手”的第三个报文段是TCP客户发送的普通确认报文段，该报文段可以携带数据，也可以不携带数据，如果不携带数据，则不消耗序号。

选项B的叙述正确。全双工是指TCP双方可以同时给对方发送TCP段。TCP将应用层PDU看成一个个字节并放入发送缓存，从缓存中提取适一定量（如发送窗口大小）的字节并构造成TCP数据报文段进行发送；UDP将应用层PDU作为一个整体，为其添加一个UDP首部，构成成UDP用户数据报进行发送。

选项C的叙述错误。因为TCP客户和TCP服务器都可以主动发起断开与对方的TCP连接，而并非只能由TCP客户发起。

选项D的叙述正确。在某些情况下，TCP释放连接可以通过“三报文挥手”完成，例如当被动关闭方在发送ACK报文段时同时发送FIN报文段（即ACK和FIN合并），从而减少报文段数量。这种情况在双方同时关闭或优化实现时可能出现。

<div style="text-align: center;"><img src="imgs/img_in_image_box_441_73_791_242.jpg" alt="Image" width="41%" /></div>


<div style="text-align: center;">特定场景下的“三报文挥手”释放TCP连接</div>


<div style="text-align: center;"><img src="imgs/img_in_image_box_471_283_759_449.jpg" alt="Image" width="33%" /></div>
