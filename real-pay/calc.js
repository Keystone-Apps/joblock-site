// The Real Pay math. Plain script: inlined into the page by scripts/build.mjs
// and loaded by test/real-pay.test.mjs. Money is integer cents.
var RealPay = (function () {
  // The half of Social Security and Medicare a boss would pay: 7.65% of 92.35%
  // of net earnings (IRS Topic 554). It makes the hourly number comparable to
  // an employee's wage, before income tax.
  var EXTRA_TAX = 0.0765 * 0.9235;
  // Our own scale, shown on the page: real pay divided by the median wage.
  var SCALE = [['a', 2], ['b', 1.5], ['c', 1.25], ['d', 1], ['f', -Infinity]];

  function cents(v) { return Math.round((Number(v) || 0) * 100); }

  function costs(i, centsPerMile) {
    return {
      supplies: cents(i.supplies),
      miles: Math.round((Number(i.miles) || 0) * centsPerMile),
      helper: cents(i.helper),
      fees: cents(i.fees),
      bills: i.monthly > 0 && i.perMonth > 0 ? Math.round(cents(i.monthly) / i.perMonth) : 0
    };
  }

  function minutes(i) {
    return (Number(i.hours) || 0) * 60 + (Number(i.driveMin) || 0) + (Number(i.adminMin) || 0);
  }

  function grade(hourlyCents, wage) {
    var ratio = hourlyCents / (wage * 100);
    return SCALE.filter(function (s) { return ratio >= s[1]; })[0][0];
  }

  // The hourly pay a B needs, rounded up to a whole dollar.
  function target(wage) { return Math.ceil(wage * 1.5); }

  function check(i, wage, centsPerMile) {
    var c = costs(i, centsPerMile);
    var charge = cents(i.charge);
    var spent = c.supplies + c.miles + c.helper + c.fees + c.bills;
    var left = charge - spent;
    var tax = left > 0 ? Math.round(left * EXTRA_TAX) : 0;
    var mins = minutes(i);
    var keep = left - tax;
    var hourly = Math.round(keep * 60 / mins);
    return { charge: charge, costs: c, spent: spent, tax: tax, keep: keep, mins: mins, hourly: hourly, grade: grade(hourly, wage) };
  }

  // Lowest price, in whole $5 steps, that pays `perHour` dollars an hour.
  function priceFor(i, perHour, centsPerMile) {
    var c = costs(i, centsPerMile);
    var spent = c.supplies + c.miles + c.helper + c.fees + c.bills;
    var need = perHour * 100 * minutes(i) / 60 / (1 - EXTRA_TAX) + spent;
    return Math.ceil((need - 1e-6) / 500) * 500;
  }

  return { check: check, priceFor: priceFor, target: target, grade: grade, SCALE: SCALE };
})();
if (typeof module !== 'undefined') module.exports = RealPay;
