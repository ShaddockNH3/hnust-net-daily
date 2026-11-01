解析：本题的答案是选项C

集线器：不隔离广播域，不隔离冲突域

● 交换机：不隔离广播域，隔离冲突域

本题给定：主机、路由器、交换机的各接口都支持全双工和半双工（CSMA/CD）自动协商，若全部按照最高性能协商成功且未划分VLAN。



路由器：隔离广播域，隔离冲突域

以上知识点相信同学们都能理解和记忆，但很多同学还“死记”过这句话：“交换机的每个接口都是一个冲突域”，进而对相关题目生搬硬套，本题的目的就是展示这句话的局限性：仅在接口工作于半双工时成立；全双工点对点链路不需要CSMA/CD，冲突域为0。

<div style="text-align: center;"><img src="imgs/img_in_image_box_79_176_414_433.jpg" alt="Image" width="39%" /></div>


<div style="text-align: center;">图(a)</div>


<div style="text-align: center;"><img src="imgs/img_in_image_box_469_176_807_433.jpg" alt="Image" width="39%" /></div>


<div style="text-align: center;">图（b）</div>


免费资源·禁止商用

平均解题时间为2分钟，之后给出解析