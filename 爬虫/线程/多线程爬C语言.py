import time
import threading
import requests
from lxml import etree
def fb(url,name):
    with open(f"C:/Users/29787/Desktop/C语言标准库/{name}",mode='w') as f:
        re=requests.get(url,headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0"});
        if re.ok:
            t1=time.time()
            print("获取成功"+f"文件{name}开始提取")
            t2=time.time()
            f.write(etree.HTML(re.text).itertext)
        else:
            print("没有")

html='''<div class="sidebar-box gallery-list">
		<div class="design" id="leftcolumn">
						<a target="_top" data-p="par" title="C 语言教程"  href="/cprogramming/c-tutorial.html" >
			C 语言教程			</a>
						<a target="_top" data-p="par" title="C 简介"  href="/cprogramming/c-intro.html" >
			C 简介			</a>
						<a target="_top" data-p="par" title="C 环境设置"  href="/cprogramming/c-environment-setup.html" >
			C 环境设置			</a>
			<a target="_top"  title="C VScode" href="/cprogramming/c-vscode.html">C VScode</a>
<a target="_top"  title="C AI 编程助手" href="/cprogramming/fitten-code-c.html">C AI 编程助手</a>
			<a target="_top" data-p="par" title="C 程序结构"  href="/cprogramming/c-program-structure.html" >
			C 程序结构			</a>
						<a target="_top" data-p="par" title="C 基础语法"  href="/cprogramming/c-basic-syntax.html" >
			C 基础语法			</a>
						<a target="_top" data-p="par" title="C 数据类型"  href="/cprogramming/c-data-types.html" >
			C 数据类型			</a>
						<a target="_top" data-p="par" title="C 变量"  href="/cprogramming/c-variables.html" >
			C 变量			</a>
						<a target="_top" data-p="par" title="C 常量"  href="/cprogramming/c-constants.html" >
			C 常量			</a>
						<a target="_top" data-p="par" title="C 存储类"  href="/cprogramming/c-storage-classes.html" >
			C 存储类			</a>
						<a target="_top" data-p="par" title="C 运算符"  href="/cprogramming/c-operators.html" >
			C 运算符			</a>
						<a target="_top" data-p="par" title="C 判断"  href="/cprogramming/c-decision.html" >
			C 判断			</a>
						<a target="_top" data-p="par" title="C 循环"  href="/cprogramming/c-loops.html" >
			C 循环			</a>
						<a target="_top" data-p="par" title="C 函数"  href="/cprogramming/c-functions.html" >
			C 函数			</a>
						<a target="_top" data-p="par" title="C 作用域规则"  href="/cprogramming/c-scope-rules.html" >
			C 作用域规则			</a>
						<a target="_top" data-p="par" title="C 数组"  href="/cprogramming/c-arrays.html" >
			C 数组			</a>
			<a target="_top" title="C enum(枚举)" href="/cprogramming/c-enum.html">C enum(枚举)</a>			<a target="_top" data-p="par" title="C 指针"  href="/cprogramming/c-pointers.html" >
			C 指针			</a>
			<a target="_top" title="C 函数指针与回调函数" href="/cprogramming/c-fun-pointer-callback.html">C 函数指针与回调函数</a>			<a target="_top" data-p="par" title="C 字符串"  href="/cprogramming/c-strings.html" >
			C 字符串			</a>
						<a target="_top" data-p="par" title="C 结构体"  href="/cprogramming/c-structures.html" >
			C 结构体			</a>
						<a target="_top" data-p="par" title="C 共用体"  href="/cprogramming/c-unions.html" >
			C 共用体			</a>
						<a target="_top" data-p="par" title="C 位域"  href="/cprogramming/c-bit-fields.html" >
			C 位域			</a>
						<a target="_top" data-p="par" title="C typedef"  href="/cprogramming/c-typedef.html" >
			C typedef			</a>
						<a target="_top" data-p="par" title="C 输入 &#038; 输出"  href="/cprogramming/c-input-output.html" >
			C 输入 & 输出			</a>
						<a target="_top" data-p="par" title="C 文件读写"  href="/cprogramming/c-file-io.html" >
			C 文件读写			</a>
						<a target="_top" data-p="par" title="C 预处理器"  href="/cprogramming/c-preprocessors.html" >
			C 预处理器			</a>
						<a target="_top" data-p="par" title="C 头文件"  href="/cprogramming/c-header-files.html" >
			C 头文件			</a>
						<a target="_top" data-p="par" title="C 强制类型转换"  href="/cprogramming/c-type-casting.html" >
			C 强制类型转换			</a>
						<a target="_top" data-p="par" title="C 错误处理"  href="/cprogramming/c-error-handling.html" >
			C 错误处理			</a>
						<a target="_top" data-p="par" title="C 递归"  href="/cprogramming/c-recursion.html" >
			C 递归			</a>
						<a target="_top" data-p="par" title="C 可变参数"  href="/cprogramming/c-variable-arguments.html" >
			C 可变参数			</a>
						<a target="_top" data-p="par" title="C 内存管理"  href="/cprogramming/c-memory-management.html" >
			C 内存管理			</a>
			<a target="_top"   title="C 未定义行为（Undefined behavior）" href="/cprogramming/undefined-behavior.html">C 未定义行为</a>			<a target="_top" data-p="par" title="C 命令行参数"  href="/cprogramming/c-command-line-arguments.html" >
			C 命令行参数			</a>
			<a target="_top" title="C 安全函数" href="/cprogramming/c-safe-func.html"> C 安全函数
<a target="_top" title="C 排序算法" href="/cprogramming/c-sort-algorithm.html">C 排序算法</a>
<a target="_top" title="C 语言实例" href="/cprogramming/c-examples.html">C 语言实例 </a>
<a target="_top" title="C 语言经典100例" href="/cprogramming/c-100-examples.html"> C 经典100例 
<a target="_top" title="C 测验" href="/cprogramming/c-quiz.html"> C 测验</a>
<br><h2 class="left">C <span class="left_h2">标准库</span></h2>			<a target="_top" data-p="par" title="C 标准库 &#8211; 参考手册"  href="/cprogramming/c-standard-library.html" >
			C 标准库 - 参考手册			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;assert.h&gt;"  href="/cprogramming/c-standard-library-assert-h.html" >
			C 标准库 - &lt;assert.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;ctype.h&gt;"  href="/cprogramming/c-standard-library-ctype-h.html" >
			C 标准库 - &lt;ctype.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;errno.h&gt;"  href="/cprogramming/c-standard-library-errno-h.html" >
			C 标准库 - &lt;errno.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;float.h&gt;"  href="/cprogramming/c-standard-library-float-h.html" >
			C 标准库 - &lt;float.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;limits.h&gt;"  href="/cprogramming/c-standard-library-limits-h.html" >
			C 标准库 - &lt;limits.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;locale.h&gt;"  href="/cprogramming/c-standard-library-locale-h.html" >
			C 标准库 - &lt;locale.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;math.h&gt;"  href="/cprogramming/c-standard-library-math-h.html" >
			C 标准库 - &lt;math.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;setjmp.h&gt;"  href="/cprogramming/c-standard-library-setjmp-h.html" >
			C 标准库 - &lt;setjmp.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;signal.h&gt;"  href="/cprogramming/c-standard-library-signal-h.html" >
			C 标准库 - &lt;signal.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;stdarg.h&gt;"  href="/cprogramming/c-standard-library-stdarg-h.html" >
			C 标准库 - &lt;stdarg.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;stddef.h&gt;"  href="/cprogramming/c-standard-library-stddef-h.html" >
			C 标准库 - &lt;stddef.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;stdio.h&gt;"  href="/cprogramming/c-standard-library-stdio-h.html" >
			C 标准库 - &lt;stdio.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;stdlib.h&gt;"  href="/cprogramming/c-standard-library-stdlib-h.html" >
			C 标准库 - &lt;stdlib.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;string.h&gt;"  href="/cprogramming/c-standard-library-string-h.html" >
			C 标准库 - &lt;string.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &#8211; &lt;time.h&gt;"  href="/cprogramming/c-standard-library-time-h.html" >
			C 标准库 - &lt;time.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &lt;stdbool.h&gt;"  href="/cprogramming/c-standard-library-stdbool-h.html" >
			C 标准库 &lt;stdbool.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &lt;stdint.h&gt;"  href="/cprogramming/c-standard-library-stdint-h.html" >
			C 标准库 &lt;stdint.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &lt;inttypes.h&gt;"  href="/cprogramming/c-standard-library-inttypes-h.html" >
			C 标准库 &lt;inttypes.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &lt;complex.h&gt;"  href="/cprogramming/c-standard-library-complex-h.html" >
			C 标准库 &lt;complex.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &lt;tgmath.h&gt;"  href="/cprogramming/c-standard-library-tgmath-h.html" >
			C 标准库 &lt;tgmath.h&gt;			</a>
						<a target="_top" data-p="par" title="C 标准库 &lt;fenv.h&gt;"  href="/cprogramming/c-standard-library-fenv-h.html" >
			C 标准库 &lt;fenv.h&gt;			</a>
				
		</div>
	</div>	
</div>'''
re2=etree.HTML(html)
RE2=re2.xpath("//a[@target='_top']/@href")
RE3=re2.xpath("//a[@target='_top']/@title")
for i,j in zip(RE2,RE3):
    h='https://www.runoob.com/'+j
    t=threading.Thread(target=fb,args=(h,j))
    t.start()
    t.join()




