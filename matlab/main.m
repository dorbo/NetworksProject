clear
% close all

% a - the graphs
a = dir('data/*data');
for n = 1:numel(a)
    % b - the features data
    b = dir( [ 'data/' a(n).name '/*data.txt'] );
    for m = 1:numel(b)
       x(n,m,:) = textread( [ 'data/' a(n).name '/' b(m).name ], '%f' );
    end
end
%%
s = size(x);
check = zeros(numel(a), numel(b));
for n = 1: numel(a)
    check(n,:) = CheckZeros(reshape(x(n,:,:), s(2:3)), 50);
end

checkAll = ones(1,numel(b));
for n = 1:numel(a)
   checkAll = checkAll & check(n,:);
end
%%
figure('Name','Features')
for n = 1:2 % numel(a)
    plotFeatures(reshape(x(n,find(checkAll),:), [numel(find(checkAll)), s(3)]));
end
 
%%
figure('Name','Consts')
for n = 1:numel(a)
    plotConsts(reshape(x(n,find(checkAll),:), [numel(find(checkAll)), s(3)]));
end

% index = [8 5; 8 7; 8 10; 8 11; 8 12; 8 17; 8 18; 9 5; 9 8; 9 13; 9 15; 10 3; 10 4; 10 5; 15 8];
% index = [8 17; 9 5; 9 13; 8 11; 9 15; 8 12; 8 18; 10 3; 10 4; 8 5; 8 7; 8 10; 9 8;];
% index = [ 9 5; 9 8; 9 15; 10 3; 10 4; 15 8; 8 5; 8 7; 8 10; 8 11; 8 12; 8 17; 8 18; 10 5];
% index = [ 8 10; 8 11; 8 12; 8 13; 8 17; 8 18];
% c = [1:13 15 17:19]
% index = [1 10; 1 15; 2 4];

%%
 index = [8 5; 8 7; 8 10; 8 11; 8 12; 8 17; 8 18; 9 5; 9 8; 9 13; 9 15; 10 3; 10 4; 10 5; 15 8];
% index = [1 7; 2 7; 4 7; 5 7; 8 7; 5 8; 1 10; 3 11; 10 7];
% index = [1 7; 4 7; 5 7; 8 7; 5 8; 1 10; 3 11];

figure('Name','pca 2d')
for n = 1:numel(a)
    plot2DPCA(reshape(x(n,find(checkAll),:), [numel(find(checkAll)), s(3)]), index);
end
 
% for k = 3:max(size(index))
%    figure('Name',['pca 2d k = ' k])
%     for n = 1:numel(a)
%         plot2DPCA(reshape(x(n,find(checkAll),:), [numel(find(checkAll)), s(3)]), index([1:k],:))
%     end 
% end