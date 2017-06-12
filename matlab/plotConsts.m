function [ ] = plotConsts( x )
% input: matrix x - each column is different feature data
% plot: the constants in the linear regression of feature j as a
%       function of feature i (in loglog) in subplot (j - column, i - row)
% no output

% linear regression of feature j as a function of feature i (in loglog)
for i = 1:min(size(x))
    for j = 1:min(size(x))
        % Good - index where log wouldn't be -inf
        Good = find(x(i,:) > 0 & x(j,:) > 0);
        beta(i,j,:) = regress(log10(x(j,Good))',[log10(x(i,Good)); ones(numel(Good),1)']');
    end
end

% z(i,j,:) - the constant in the linear regression
for i = 1:min(size(x))
    for j = 1:min(size(x))
        z(i,j,:) = log10(x(j,:)) - beta(i,j,1) * log10(x(i,:));
    end
end

%ignoring inf and nan results
Good = ones(size(z(1,1,:)));
for i = 1:min(size(x))
    for j = 1:min(size(x))
        Good = Good & (~isinf(z(i,j,:))) & (~isnan(z(i,j,:)));
    end
end
Good = reshape(Good,[1 numel(Good)]);

% plot consts of regression
for i = 1:min(size(x))
    for j = 1:min(size(x))
        subplot(s,s,(i-1)*s+j)
        Good = (x(i,:) > 0 & x(j,:) > 0);
        plot(reshape(z(i,j,find(Good)), [1 numel(find(Good))]), 0, '*')
    end
end

end
