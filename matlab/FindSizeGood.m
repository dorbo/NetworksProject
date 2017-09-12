function [ si ] = FindSizeGood( x, index  )
%UNTITLED3 Summary of this function goes here
%   Detailed explanation goes here

s = min(size(x));
sindex = max(size(index));

% Good - index where log wouldn't be complex
Good = ones(size(x(index(1,1),:)));
for k = 1:sindex
    i = index(k,1);
    j = index(k,2);
    
    Good = Good & (x(i,:) > 0 & x(j,:) > 0);
end
Good = reshape(Good,[1 numel(Good)]);

% linear regression of feature j as a function of feature i (in loglog)
beta = zeros(s,s,2);
z = zeros(s,s,numel(find(Good)));
for i = 1:s
    for j = 1:s
        beta(i,j,:) = regress(log10(x(j, find(Good)))',[log10(x(i, find(Good))); ones(1,numel(find(Good)))]');
        
        % z(i,j,:) - the constant in the linear regression
        z(i,j,:) = log10(x(j,find(Good)) - beta(i,j,1) * log10(x(i,find(Good))));
    end
end

% % ignoring inf and nan results
% Good = ones([1 1 numel(x(1,1,:))]);
% for k = 1:max(size(index))   
%     i = index(k,1);
%     j = index(k,2);
%     Good = Good & (~isinf(z(i,j,:))) & (~isnan(z(i,j,:)));
% end
% Good = reshape(Good,[1 numel(Good)]);

si = numel(find(Good));

end

