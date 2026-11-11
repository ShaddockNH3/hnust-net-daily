假设主机A主动发起与主机B的TCP连接。在TCP连接建立过程中，A发送的第一个TCP报文段的序号为2027，B接受A的TCP连接请求并进入状态s；A发送的第二个TCP报文段携带了408B的数据。TCP连接建立成功后，A发送给B的第一个TCP数据报文段的序号为n，则状态s和序号n分别是（C）。

A. ESTABLISHED, 2436 B. ESTABLISHED, 2437 C. SYN-RCVD, 2436 D. SYN-RCVD, 2437

解析：



<div style="text-align: center;"><img src="imgs/img_in_image_box_168_127_664_362.jpg" alt="Image" width="58%" /></div>


TCP规定：

SYN标志位被置1的报文段不能携带数据，但要消耗掉一个序号。

普通的TCP确认报文段（仅ACK标志位被置1）可以携带数据，也可以不携带数据。若不携带数据，则不消耗序号。