import jieba
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from PIL import Image
import numpy as np

# 1. 准备文本与停用词
text = "这里输入你的文本内容，比如一篇文章或关键词列表"
stop_words = {"的", "了", "是", "我", "你"}  # 自定义停用词
# 2. 中文分词并过滤停用词
words = jieba.cut(text)
word_list = [word for word in words if word not in stop_words and len(word) > 1]
word_string = " ".join(word_list)
# 3. 加载自定义形状（可选）
mask = np.array(Image.open("shape.png"))  # 白底透明图效果最佳
# 4. 生成词云
wc = WordCloud(
    font_path="simhei.ttf",  # 中文字体路径，需自行提供
    background_color="white",
    width=800, height=600,
    max_words=200,
    mask=mask  # 应用自定义形状
).generate(word_string)
# 5. 显示与保存
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.show()
wc.to_file("wordcloud.png")