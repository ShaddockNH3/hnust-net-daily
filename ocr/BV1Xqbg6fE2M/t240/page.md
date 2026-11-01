待传输的信息为12位，采用二进制海明（汉明）码进行校验，要求能够发现并纠正任意一位错误（不要求检测两位错），则所需冗余校验位数至少是（C）。

A. 3 B. 4 C. 5 D. 6

解析 海明校验码中数据位与校验位的长度关系

<div style="text-align: center;"><img src="imgs/img_in_image_box_26_180_539_443.jpg" alt="Image" width="60%" /></div>


对于本题： $ 12 + r \leq 2^r - 1 $

解得  $ r \geq 5 $

免费资源·禁止商用