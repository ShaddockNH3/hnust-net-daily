FTP客户与FTP服务器的某个通信过程如图所示。在该过程中，FTP客户与FTP服务器之间建立TCP连接的次数记为n；首次建立TCP连接时，FTP客户发送的TCP连接请求报文段的目的端口号记为d；除了所建立的第一个TCP连接外，对于新建立的其他TCP连接，FTP服务器使用的端口号都大于1023；整个通信过程未出现任何差错。则n、d、FTP采用的工作模式分别是什么？

## 解析：n=3，d=21，FTP采用被动模式（PASV）

## FTP服务器

<div style="text-align: center;"><img src="imgs/img_in_image_box_26_180_842_450.jpg" alt="Image" width="95%" /></div>


免费资源·禁止商用