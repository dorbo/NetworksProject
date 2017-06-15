function [ ] = plotConsts( x )
% input: matrix x - each column is different feature data
% plot: the constants in the linear regression of feature j as a
%       function of feature i (in loglog) in subplot (j - column, i - row)
% no output

% linear regression of feature j as a function of feature i (in loglog)
for i = 1:min(size(x))
    for j = 1:min(size(x))
        % Good - index where log wouldn't be -inf
        Good = find((x(i,:) > 0) & (x(j,:) > 0));
        Good = reshape(Good,[1 numel(Good)]);
        beta(i,j,:) = regress(log10(x(j,Good))',[log10(x(i,Good)); ones(1,numel(Good))]');
    end
end

% z(i,j,:) - the constant in the linear regression
for i = 1:min(size(x))
    for j = 1:min(size(x))
        z(i,j,:) = log10(x(j,:)) - beta(i,j,1) * log10(x(i,:));
    end
end

% plot consts of regression
s = min(size(x));
for i = 1:min(size(x))
    for j = 1:min(size(x))
        subplot(s,s,(i-1)*s+j)
        % ignoring inf and nan results
        Good = (~isinf(z(i,j,:))) & (~isnan(z(i,j,:)));
        plot(reshape(z(i,j,find(Good)), [1 numel(find(Good))]), zeros(1, numel(find(Good))), '*')
        hold on
    end
end

end
