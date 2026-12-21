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

  // With a crew, the price is graded on everyone's time: what's left before
  // the crew is paid, divided by all the hours worked. Otherwise an owner who
  // stops by for 15 minutes would "make" $500 an hour.
  function labor(i, c) {
    var crew = c.helper > 0 && i.helperHours > 0;
    return { crew: crew, other: c.supplies + c.miles + c.fees + c.bills + (crew ? 0 : c.helper), mins: minutes(i) + (crew ? i.helperHours * 60 : 0) };
  }

  function check(i, wage, centsPerMile) {
    var c = costs(i, centsPerMile), l = labor(i, c), charge = cents(i.charge);
    var pool = charge - l.other;
    var tax = pool > 0 ? Math.round(pool * EXTRA_TAX) : 0;
    var hourly = Math.round((pool - tax) * 60 / l.mins);
    return { charge: charge, costs: c, crew: l.crew, spent: l.other + (l.crew ? c.helper : 0), tax: tax, keep: pool - tax - (l.crew ? c.helper : 0), mins: l.mins, hourly: hourly, grade: grade(hourly, wage) };
  }

  // Lowest price, in whole $5 steps, that pays `perHour` dollars an hour.
  function priceFor(i, perHour, centsPerMile) {
    var l = labor(i, costs(i, centsPerMile));
    var need = perHour * 100 * l.mins / 60 / (1 - EXTRA_TAX) + l.other;
    return Math.ceil((need - 1e-6) / 500) * 500;
  }

  // The price table: jobs over 8 hours are driven to once per day.
  function table(t, centsPerMile) {
    return t.table.map(function (h) {
      var days = Math.ceil(h / 8);
      return [h, priceFor({ hours: h, driveMin: t.ex.driveMin * days, miles: t.ex.miles * days, supplies: t.ex.supplies }, target(t.wage), centsPerMile)];
    });
  }

  function an(s) { return (/^[aeiou]|^HVAC/i.test(s) ? 'an ' : 'a ') + s; }
  function wageNote(t) { return 'U.S. middle, ' + t.wageNote + ', before overtime. The top 10% make about $' + Math.round(t.top) + ' or more.'; }

  // Every word on the page that changes with the trade.
  function words(t) {
    var days = t.table[t.table.length - 1] > 8;
    return {
      unit: t.unit, ask: t.ask, askHint: t.askHint || '', drive: t.drive || 'Driving, there and back', driveHint: t.driveHint,
      Units: t.units.charAt(0).toUpperCase() + t.units.slice(1), crewPaid: 'Paid to ' + t.crew, crewHours: (t.crew === 'crew' ? 'Crew' : 'Their') + ' hours, all together',
      feesAsk: t.feesAsk, adminAsk: t.adminAsk,
      needs: 'What ' + an(t.unit) + ' needs to cost for a B',
      tableNote: 'For one person, with ' + t.ex.driveMin + ' minutes and ' + t.ex.miles + ' miles of driving' + (days ? ' each 8-hour day' : '') + ', plus $' + t.ex.supplies + ' in ' + t.supplies.toLowerCase() + '. Pays at least $' + target(t.wage) + ' an hour.',
      wageLine: '$' + t.wage.toFixed(2) + ' an hour for ' + t.worker + 's. ' + wageNote(t)
    };
  }

  return { check: check, table: table, words: words, wageNote: wageNote, priceFor: priceFor, target: target, grade: grade, SCALE: SCALE };
})();
if (typeof module !== 'undefined') module.exports = RealPay;
