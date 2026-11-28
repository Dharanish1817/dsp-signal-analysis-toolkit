fs=1000; t=(0:2*fs-1)/fs;
x=sin(2*pi*50*t)+0.5*sin(2*pi*200*t);
b=fir1(64,100/(fs/2)); y=filter(b,1,x);
[b,a]=butter(4,100/(fs/2)); z=filter(b,a,x);
subplot(2,1,1); plot(t(1:100),[x(1:100);y(1:100);z(1:100)]'); legend('Input','FIR','IIR'); xlabel('Seconds');
subplot(2,1,2); n=length(x); f=(0:n/2)*fs/n;
A=abs(fft([x;y;z],[],2))/n; A(:,2:n/2)=2*A(:,2:n/2);
plot(f,A(:,1:n/2+1)'); xlabel('Hz'); legend('Input','FIR','IIR');
