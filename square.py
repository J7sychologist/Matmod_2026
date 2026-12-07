import math
a=1
b=9
n=8
sm=0
def f(x):
	return 1/x
	
	
def main():
	s_l = 0
	s_r=0
	s_m=0
	h = (b-a)/n
	for i in range(a, b+1):
		x_l=a+i*h
		x_r=a+h*(i+1)
		
		s_l += f(x_l)#значение функции лев.пр
		s_r+=f(x_r)#значение функции прав.пр
		s_m+=f((x_l+x_r)/2)#значение функции ср.пр
	#площади	
	s_l *= h
	s_r*=h
	s_m*=h
	s_nl=math.log(b)-math.log(a)#по формуле ньютона-л
	
	print(s_l)#метод левых прямоуг
	print(s_r)#метод правых прямоуг
	print(s_m)#метод средних прямоуг
	print(s_nl)#метод ньютона-л
	#абсолютные отклонения
	print(round(s_l-s_nl,4))
	print(round(s_r-s_nl,4))
	print(round(s_m-s_nl,4))
		

main()
