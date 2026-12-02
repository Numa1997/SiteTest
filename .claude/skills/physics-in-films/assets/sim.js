// Two coupled angles with a mass matrix M = [[A, C cos d], [C cos d, B]], d = th1 - th2, and potential -U1 cos th1 - U2 cos th2.
// P = [A, B, C, U1, U2] in kg m^2 and J. Two equal uniform rods (1 kg, 1 m, g = 9.8): [4/3, 1/3, 1/2, 14.7, 4.9].
// Gravity off: U1 = U2 = 0. Rods that do not drag each other (lower rod hung at its middle): [4/3, 1/12, 0, 14.7, 0].
// State s = [th1, th2, p1, p2] (rad, kg m^2/s). Hamilton's equations, RK4, 1/2400 s, stored 240 times a second.
function deriv(P, s) {
    const [A, B, C, U1, U2] = P, [a, b, p1, p2] = s, d = a - b, c = C * Math.cos(d), D = A * B - c * c, cp = -C * Math.sin(d);
    const Tk = (B * p1 * p1 - 2 * c * p1 * p2 + A * p2 * p2) / (2 * D), dT = -cp * p1 * p2 / D + Tk * 2 * c * cp / D;
    return [(B * p1 - c * p2) / D, (A * p2 - c * p1) / D, -dT - U1 * Math.sin(a), dT - U2 * Math.sin(b)];
}
function run(P, s0, T) {
    const h = 1 / 2400, n = Math.round(T * 240), r = new Float64Array((n + 1) * 4); let s = s0.slice();
    for (let i = 0; i <= n; i++) { r.set(s, 4 * i); for (let j = 0; j < 10; j++) {
        const k1 = deriv(P, s), k2 = deriv(P, s.map((v, q) => v + h / 2 * k1[q])), k3 = deriv(P, s.map((v, q) => v + h / 2 * k2[q])), k4 = deriv(P, s.map((v, q) => v + h * k3[q]));
        s = s.map((v, q) => v + h / 6 * (k1[q] + 2 * k2[q] + 2 * k3[q] + k4[q])); } }
    return { r, T, P };
}
function state(R, t) {          // the state at time t, linear between stored samples
    const u = Math.min(R.T, Math.max(0, t)) * 240, i = Math.min(Math.floor(u), R.r.length / 4 - 2), f = u - i;
    return [0, 1, 2, 3].map(q => R.r[4 * i + q] + (R.r[4 * i + 4 + q] - R.r[4 * i + q]) * f);
}
function energy(P, s) {         // total energy, for the drift check
    const [A, B, C, U1, U2] = P, c = C * Math.cos(s[0] - s[1]), D = A * B - c * c;
    return (B * s[2] * s[2] - 2 * c * s[2] * s[3] + A * s[3] * s[3]) / (2 * D) - U1 * Math.cos(s[0]) - U2 * Math.cos(s[1]);
}
function omegaAtStrike(P, p) {  // angular speeds just after a strike from hanging still: M^-1 p at d = 0
    const [A, B, C] = P, D = A * B - C * C; return [(B * p[0] - C * p[1]) / D, (A * p[1] - C * p[0]) / D];
}
