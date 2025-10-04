%%
s = size(x);
[~,numFtr,~]=size(x);
all = zeros(numFtr,numFtr, numel(graphs),2); 
for n = 1:numel(graphs)
    all=TestPlotConsts(reshape(x(n,:,1:snapsSize(n)), [s(2) snapsSize(n)]),all, n);
end

finalAns=zeros(numFtr,numFtr);
%regression on the feature i as a function of j and j as the function of i is equel
%therefor only half the matrix is required 
for i=1:numFtr
    for j=1:numFtr
        if i ~= j
            % for evey two features, data has in 1st column the mean and the 2nd the std 
            data=zeros(numel(graphs),2);
            for n=1:numel(graphs)
                data(n,1)=(all(i,j,n,1));
                data(n,2)=(all(i,j,n,2));
            end

            %coefficient of variation
            distancesum=0;
            %max(size(data)) because data is 2*numofgraphs matrix
            for k=1:max(size(data))
                for l=1:max(size(data))
                    distancesum=distancesum+abs(data(l)-data(k));
                end
            end
            distmean=distancesum./max(size(data));
            covmean=mean(data(:,2));
            gap=vpa(covmean./distmean);
            finalAns(i,j)=gap;
        end
    end
end

sizex=size(x);
index=zeros(count,2);
for c = 1:count
    maxM = max(max(finalAns));
    for i = 1:sizex(2)
        for j = 1:sizex(2)
            if finalAns(i,j) == maxM
                index(c,1) = i;
                index(c,2) = j;
                finalAns(i,j) = 0;
                finalAns(j,i) = 0;
            end
        end
    end
end