% Module 1 calculations in MATLAB language.
here = fileparts(mfilename('fullpath'));
d = csvread(fullfile(here, 'data', 'gistemp.csv'), 2, 0);
y = d(:,1);  a = d(:,2);
Q = @(z) 0.5*erfc(z/sqrt(2));

fprintf('L1 one hot day moves the average by %.4f C\n', 6/(30*31));
fprintf('L1 extreme days: %.1f%% -> %.1f%%\n', 100*Q(2), 100*Q(1));

Tb = (340*0.71/5.670e-8)^0.25 - 273.15;
fprintf('L2 Earth without greenhouse gases: %.1f C\n', Tb);
fprintf('L2 farm: %.1f t CO2e\n', 50*1 + 1*28 + 0.01*273);

k = y >= 1996 & y <= 2025;  p = polyfit(y(k)-2010, a(k), 1);
s = y >= 2016 & y <= 2021;  q = polyfit(y(s)-2018, a(s), 1);
fprintf('L3 trend 1996-2025: %.2f C per decade, 2016-2021: %.2f\n', 10*p(1), 10*q(1));

fprintf('L4 crop loss: $%.0f, 10-year flood chance: %.0f%%\n', 10*5*0.12*200, 100*(1-0.9^10));

plot(y, a, '.', y(k), polyval(p, y(k)-2010), '-');
xlabel('year'); ylabel('anomaly, C (base 1951-1980)'); title('NASA GISTEMP and the 30-year trend');
