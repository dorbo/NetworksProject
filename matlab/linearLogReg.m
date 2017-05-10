function reg = linearLogReg(a, b, len)
% linear regress of log(b) = m * log(a) + n
% returns [n, m]
%check for 0 in a
indexA = ones(len,1);
for i = 1:len
    if a(i) == 0
        indexA(i) = 0;
    end     
end

%check for 0 in b
indexB = ones(len,1);
for i = 1:len
    if b(i) == 0
        indexB(i) = 0;
    end     
end

k = 1;
for i = 1:len
    if indexA(i) == 1 && indexB(i) == 1
        x1(k) = log(a(i));
        y(k) = log(b(i));
        k = k + 1;
    end
end

x = [ones(size(x1))' x1'];
reg = regress(y', x);

end
