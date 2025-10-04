function [ index ] = chooseIndex(CV, count)
% CV - matrix with CV a according to log(featurej) as a functuon of
% log(featurei)
% count - the amount of couples i,j want in the index later

[n,m] = size(CV);

index=zeros(count,2);

for c = 1:count
    maxM = max(max(CV));
    for i = 1:n
        for j = 1:m
            if CV(i,j) == maxM
                index(c,1) = i;
                index(c,2) = j;
                CV(i,j) = 0;
                CV(j,i) = 0;
            end
        end
    end
end

end