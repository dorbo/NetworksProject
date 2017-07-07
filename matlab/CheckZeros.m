function [ arr ] = CheckZeros( x, th )
% checks if there are more than th non zeros numbers in each row
s = min(size(x));
arr = zeros(1, s);

for i = 1:s
    if numel(find(x(i,:)>0)) > th
        arr(i) = 1;
    end
end

end