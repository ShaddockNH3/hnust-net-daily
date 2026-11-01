下图为某种QAM的星座图，这种QAM的类型与码元X可能表示的比特串是（D）。

A. QAM-4, 1001 B. QAM-4, 0111 C. QAM-16, 0110 D. QAM-16, 1110


<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>○</td><td style='text-align: center; word-wrap: break-word;'>○</td><td style='text-align: center; word-wrap: break-word;'>○</td><td style='text-align: center; word-wrap: break-word;'>○</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>○</td><td style='text-align: center; word-wrap: break-word;'>○</td><td style='text-align: center; word-wrap: break-word;'>○</td><td style='text-align: center; word-wrap: break-word;'>○</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>○</td><td style='text-align: center; word-wrap: break-word;'>X</td><td style='text-align: center; word-wrap: break-word;'>1111</td><td style='text-align: center; word-wrap: break-word;'>○</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>○</td><td style='text-align: center; word-wrap: break-word;'>●</td><td style='text-align: center; word-wrap: break-word;'>○</td><td style='text-align: center; word-wrap: break-word;'>○</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>○</td><td style='text-align: center; word-wrap: break-word;'>○</td><td style='text-align: center; word-wrap: break-word;'>○</td><td style='text-align: center; word-wrap: break-word;'>○</td></tr></table>

## 解析：

■ 星座图中共有16个星座点（也可以通过图中给定码元表示比特串1111为4位，反推QAM调制出16种不同码元），因此为QAM-16，每个码元可携带 $ \log_2 16 = 4 $个比特（的信息量）。

QAM-16通常采用格雷码映射，即相邻码元所表示的比特串仅有1位不同（海明距离=1）。本题中，X可能是0111、1011、1101、1110。