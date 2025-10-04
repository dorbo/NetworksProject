function all = TestPlotConsts( x , all, n)
% input: matrix x - each column is different feature data
% plot: the constants in the linear regression of feature j as a
%       function of feature i (in loglog) in subplot (j - column, i - row)
% no output

sizex = size(x);
s = min(size(x));

% linear regression of feature j as a function of feature i (in loglog)
beta = zeros(1,2);
z = zeros(s,s,sizex(2));
for i = 1:s
    for j = 1:s
        if i ~= j
            % Good - index where log wouldn't be -inf
            Good = find((x(i,:) > 0) & (x(j,:) > 0));
            Good = reshape(Good,[1 numel(Good)]);
            % beta = regress(log10(x(j,Good))',[log10(x(i,Good)); ones(1,numel(Good))]');
            if numel(Good) > 0
                    beta = regress(reshape(log10(x(j,Good)), [1 numel(Good)])', [reshape(log10(x(i,Good)),[1 numel(Good)]); ones(1,numel(Good))]');
                    z(i,j,1:numel(Good)) = log10(x(j,Good)) - beta(1) * log10(x(i,Good));
                    all(i,j,n,1)=mean(z(i,j,find(Good)));
                    all(i,j,n,2)=std(z(i,j,find(Good)));
            end
        end
    end
end

end


