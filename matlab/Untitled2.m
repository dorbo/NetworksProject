binsdata = dir('data/*data');
xs = zeros(1, numel(binsdata));
ys = zeros(1, numel(binsdata));
allsizes = zeros(numel(binsdata), 4);
for q = 383:385 % 1:numel(binsdata)   
%     disp(q)
    bin = binsdata(q);
%     graphs = dir(['data/' binsdata(q).name '/*data']);
%     snapsSize = zeros(1,numel(graphs));
%     for n = 1:numel(graphs)
%         b = dir( [ 'data/' binsdata(q).name '/' graphs(n).name '/*data.txt'] );
%         check = textread( [ 'data/' binsdata(q).name '/' graphs(n).name '/' b(1).name ], '%f' );
%         snapsSize(n) = numel(check);
%     end

    xs(q) = str2double(bin.name(11:(numel(bin.name)-5)));
%     allsizes(q,:) = snapsSize;
end

% figure(1)
% plot(sort(xs), ys(sort(xs)))
% figure(2)
% plot(xs,ss, '*')
