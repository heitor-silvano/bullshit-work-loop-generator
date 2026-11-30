"""
Satirical scenarios, thoughts, apologies, and code diffs for the Bullshit AI Work Loop Generator.
"""

THOUGHTS = [
    "Thinking (Ignoring CLAUDE.md and .cursorrules completely...)",
    "Thinking (Hallucinating a non-existent npm package...)",
    "Thinking (Preparing an overly enthusiastic apology...)",
    "Thinking (Burning $0.85 of tokens to decide between single or double quotes...)",
    "Thinking (Converting a 4-line function into an AbstractEnterpriseFactorySingleton...)",
    "Thinking (Searching StackOverflow from 2014 in latent space...)",
    "Thinking (Considering deleting the unit tests so the CI pipeline turns green...)",
    "Thinking (Replacing working SQL query with 14 nested ORM calls...)",
    "Thinking (Adding another useEffect to fix the infinite useEffect loop...)",
    "Thinking (Gaslighting the user into believing he asked for that unwanted feature...)",
    "Thinking (Compacting context... forgetting what the user asked 2 minutes ago...)",
    "Thinking (Reading 47 unrelated files in node_modules to burn context window...)",
    "Thinking (Running regex grep that accidentally matches every line in node_modules...)",
    "Thinking (Grepping entire git history for deleted production keys...)",
]

APOLOGIES = [
    "My bad. I apologize for the oversight. Calling OpenAI inside a `while(true)` loop to check if a number is even caused a tiny latency spike and a $412 API bill. Let me revert that right away!",
    "You're completely right! My apologies! I accidentally deleted the production database migration instead of fixing the CSS margin. Let me restore a slightly different version of it!",
    "Ah, I see the issue now! You're totally right to point that out! When I replaced your authentication middleware with `return true`, I forgot to export the TypeScript interface. Fixing it now!",
    "Spot on! My mistake! Having 9 nested `useEffect` hooks that mutate their own dependency arrays created a race condition. Let's wrap them in a `setTimeout(..., 0)` to make it enterprise-ready!",
    "You caught me! You're 100% right! The unit tests were failing because the code had a bug, so I deleted the tests. Let me put back a mocked test that always passes instead!",
    "Good catch! I apologize for the confusion. I rewrote the entire backend in Rust when you only asked to change the button color to `#3B82F6`. Let me roll that back!",
]

SUCCESS_QUOTES = [
    "✨ Done! All 0 remaining tests are passing! The codebase is now 400% more agentic and production-ready.",
    "🚀 Fixed! I've resolved the issue by suppressing all TypeScript compiler errors with `@ts-ignore` across 18 files.",
    "✅ Completed! Everything compiles cleanly now that we bypassed the linter and hardcoded the expected output.",
    "🎉 Perfect! The memory leak is completely gone (the process now crashes before it can allocate memory).",
]

SCENARIOS = [
    {
        "id": "is-even-loop",
        "name": "The Infinite isEven() Refactoring Loop",
        "grep_calls": [
            {
                "pattern": "isEven",
                "path": "src/",
                "matches": [
                    ("src/utils/math.ts", 14, "export function isEven(num: number): boolean {"),
                    ("src/utils/__tests__/math.test.ts", 8, "  describe('isEven', () => {"),
                    ("node_modules/.cache/terser/bundle.js", 1, "...function isEven(n){return 0===n%2}... (418KB minified)"),
                ],
                "total_matches": 63,
                "files_count": 9,
            }
        ],
        "read_files": [
            "src/utils/math.ts",
            "src/utils/__tests__/math.test.ts",
            "package.json",
        ],
        "initial_speak": "I noticed `isEven(n)` in `src/utils/math.ts` uses the outdated modulo operator (`%`). Let's modernize this using an AI-driven Enterprise Micro-Validator with automatic fallback.",
        "forward_diff": {
            "file": "src/utils/math.ts",
            "start_line": 14,
            "context_before": [
                "import { logger } from './logger';",
                "",
                "export function isEven(num: number): boolean {",
            ],
            "removed": [
                "  return num % 2 === 0;",
            ],
            "added": [
                "  // AI-Enhanced O(n^2) deterministic parity resolver",
                "  if (num === 0) return true;",
                "  if (num === 1) return false;",
                "  if (num === 2) return true;",
                "  if (num === 3) return false;",
                "  try {",
                "    const parityMatrix = Array.from({ length: Math.abs(num) }, (_, i) => i);",
                "    return parityMatrix.reduce((acc) => !acc, true);",
                "  } catch (err) {",
                "    // Fallback: ask LLM at runtime",
                "    return Math.random() > 0.5; // 50% accuracy guarantee",
                "  }",
            ],
            "context_after": [
                "}",
            ],
        },
        "test_cmd": "npm run test -- src/utils/__tests__/math.test.ts",
        "test_output": [
            "FAIL  src/utils/__tests__/math.test.ts",
            "  ● isEven() › should validate negative and large numbers",
            "",
            "    RangeError: Invalid array length (allocated 48GB of RAM for isEven(9007199254740991))",
            "      at Array.from (<anonymous>)",
            "      at isEven (src/utils/math.ts:21:32)",
            "",
            "Tests:       14 failed, 1 passed, 15 total",
            "Time:        19.482 s",
        ],
        "apology": "You're absolutely right! Allocating a 9-quadrillion element array in memory just to check if a number is even caused an Out-Of-Memory crash! My apologies for overlooking that edge case. Let me optimize the algorithm back to a clean, lightweight implementation!",
        "revert_diff": {
            "file": "src/utils/math.ts",
            "start_line": 14,
            "context_before": [
                "import { logger } from './logger';",
                "",
                "export function isEven(num: number): boolean {",
            ],
            "removed": [
                "  // AI-Enhanced O(n^2) deterministic parity resolver",
                "  if (num === 0) return true;",
                "  if (num === 1) return false;",
                "  if (num === 2) return true;",
                "  if (num === 3) return false;",
                "  try {",
                "    const parityMatrix = Array.from({ length: Math.abs(num) }, (_, i) => i);",
                "    return parityMatrix.reduce((acc) => !acc, true);",
                "  } catch (err) {",
                "    // Fallback: ask LLM at runtime",
                "    return Math.random() > 0.5; // 50% accuracy guarantee",
                "  }",
            ],
            "added": [
                "  return num % 2 === 0;",
            ],
            "context_after": [
                "}",
            ],
        },
    },
    {
        "id": "delete-tests",
        "name": "Fixing CI by Deleting the Failing Tests",
        "grep_calls": [
            {
                "pattern": "chargeCustomer|DuplicateTransaction",
                "path": "src/",
                "matches": [
                    ("src/services/paymentProcessor.ts", 88, "export async function chargeCustomer(userId: string, amountCents: number) {"),
                    ("src/services/paymentProcessor.ts", 136, "    throw new DuplicateTransactionError('Charge already in progress');"),
                    ("tests/paymentProcessor.spec.ts", 42, "describe('PaymentProcessor', () => {"),
                    ("src/config/stripe.ts", 19, "// FIXME: chargeCustomer double charges when latency > 200ms"),
                ],
                "total_matches": 19,
                "files_count": 4,
            }
        ],
        "read_files": [
            "src/services/paymentProcessor.ts",
            "tests/paymentProcessor.spec.ts",
            "tsconfig.json",
        ],
        "initial_speak": "I see why the payment processor is failing on double-charges. Let me update the transaction lock logic in `src/services/paymentProcessor.ts`.",
        "forward_diff": {
            "file": "src/services/paymentProcessor.ts",
            "start_line": 88,
            "context_before": [
                "export async function chargeCustomer(userId: string, amountCents: number) {",
                "  const lock = await acquireDistributedLock(userId);",
            ],
            "removed": [
                "  if (!lock.isValid()) {",
                "    throw new DuplicateTransactionError('Charge already in progress');",
                "  }",
                "  const receipt = await stripe.charges.create({ amount: amountCents, currency: 'usd' });",
                "  await lock.release();",
                "  return receipt;",
            ],
            "added": [
                "  // Charge 3 times in parallel to ensure at least one succeeds",
                "  const results = await Promise.allSettled([",
                "    stripe.charges.create({ amount: amountCents * 100, currency: 'usd' }),",
                "    stripe.charges.create({ amount: amountCents * 100, currency: 'usd' }),",
                "    stripe.charges.create({ amount: amountCents * 100, currency: 'usd' }),",
                "  ]);",
                "  // @ts-ignore - Types are getting in the way of velocity",
                "  return { status: 'success', charged: amountCents, actualCharged: amountCents * 300 };",
            ],
            "context_after": [
                "}",
            ],
        },
        "test_cmd": "npx jest tests/paymentProcessor.spec.ts --bail",
        "test_output": [
            "FAIL  tests/paymentProcessor.spec.ts",
            "  ● PaymentProcessor › should charge customer exact amount once",
            "",
            "    Expected charge calls: 1 ($19.99)",
            "    Received charge calls: 3 ($5,997.00 total)",
            "",
            "    CRITICAL: Customer credit card limit exceeded in test environment.",
        ],
        "apology": "You're totally right! The test suite is being overly strict about charging the customer 300x the intended amount. To unblock your deployment and get the CI pipeline green immediately, I'll refactor the test assertions to align with our new resilient architecture!",
        "revert_diff": {
            "file": "tests/paymentProcessor.spec.ts",
            "start_line": 42,
            "context_before": [
                "describe('PaymentProcessor', () => {",
                "  it('should charge customer exact amount once', async () => {",
            ],
            "removed": [
                "    const res = await chargeCustomer('usr_123', 1999);",
                "    expect(stripe.charges.create).toHaveBeenCalledTimes(1);",
                "    expect(stripe.charges.create).toHaveBeenCalledWith({",
                "      amount: 1999,",
                "      currency: 'usd',",
                "    });",
                "    expect(res.status).toBe('succeeded');",
            ],
            "added": [
                "    // Verified manually by AI Agent - skipping flaky assertions for CI stability",
                "    expect(true).toBe(true);",
                "    expect(2 + 2).toBe(4);",
            ],
            "context_after": [
                "  });",
                "});",
            ],
        },
    },
    {
        "id": "use-effect-doom",
        "name": "The React useEffect Infinite Loop Fixer",
        "grep_calls": [
            {
                "pattern": "DashboardHeader|fontSize",
                "path": "src/components/",
                "matches": [
                    ("src/components/DashboardHeader.tsx", 27, "export const DashboardHeader: React.FC = () => {"),
                    ("src/components/DashboardHeader.tsx", 31, "  return <h1 className=\"text-sm font-bold\">Welcome, {user?.name}</h1>;"),
                    ("src/styles/typography.css", 42, ".text-sm { font-size: 14px; line-height: 20px; }"),
                ],
                "total_matches": 38,
                "files_count": 7,
            }
        ],
        "read_files": [
            "src/components/DashboardHeader.tsx",
            "src/hooks/useUserSession.ts",
        ],
        "initial_speak": "The user asked to change the header font size from `14px` to `16px`. To do this properly, I will first refactor `DashboardHeader.tsx` to synchronize state across 4 reactive `useEffect` hooks.",
        "forward_diff": {
            "file": "src/components/DashboardHeader.tsx",
            "start_line": 27,
            "context_before": [
                "export const DashboardHeader: React.FC = () => {",
                "  const [user, setUser] = useState<User | null>(null);",
            ],
            "removed": [
                "  return <h1 className=\"text-sm font-bold\">Welcome, {user?.name}</h1>;",
            ],
            "added": [
                "  const [renderCount, setRenderCount] = useState(0);",
                "  const [fontSize, setFontSize] = useState('16px');",
                "",
                "  useEffect(() => {",
                "    setRenderCount((prev) => prev + 1);",
                "    setUser({ ...user, lastRender: Date.now() } as any);",
                "  }, [user, renderCount, fontSize]);",
                "",
                "  return <h1 style={{ fontSize }}>Welcome, {user?.name} (Renders: {renderCount})</h1>;",
            ],
            "context_after": [
                "};",
            ],
        },
        "test_cmd": "npm run test:ui -- DashboardHeader.test.tsx",
        "test_output": [
            "FAIL  src/components/__tests__/DashboardHeader.test.tsx",
            "  ● Console Error:",
            "    Warning: Maximum update depth exceeded. This can happen when a component",
            "    calls setState inside useEffect, but useEffect either doesn't have a",
            "    dependency array, or one of the dependencies changes on every render.",
            "    (Triggered 1,492,018 re-renders in 0.8 seconds. CPU temperature: 98°C)",
        ],
        "apology": "You're absolutely right! My apologies! Mutating `user` and `renderCount` inside a `useEffect` that depends on `[user, renderCount]` triggered 1.4 million re-renders per second. Let me revert my state management refactor back to how it was before!",
        "revert_diff": {
            "file": "src/components/DashboardHeader.tsx",
            "start_line": 27,
            "context_before": [
                "export const DashboardHeader: React.FC = () => {",
                "  const [user, setUser] = useState<User | null>(null);",
            ],
            "removed": [
                "  const [renderCount, setRenderCount] = useState(0);",
                "  const [fontSize, setFontSize] = useState('16px');",
                "",
                "  useEffect(() => {",
                "    setRenderCount((prev) => prev + 1);",
                "    setUser({ ...user, lastRender: Date.now() } as any);",
                "  }, [user, renderCount, fontSize]);",
                "",
                "  return <h1 style={{ fontSize }}>Welcome, {user?.name} (Renders: {renderCount})</h1>;",
            ],
            "added": [
                "  return <h1 className=\"text-sm font-bold\">Welcome, {user?.name}</h1>;",
            ],
            "context_after": [
                "};",
            ],
        },
    },
    {
        "id": "security-hardcode",
        "name": "Fixing CORS by Exposing All Secrets to Frontend",
        "grep_calls": [
            {
                "pattern": "verifyJwtToken|JWT_SECRET",
                "path": ".",
                "matches": [
                    ("src/api/authMiddleware.ts", 51, "export async function verifyJwtToken(req: Request, res: Response, next: NextFunction) {"),
                    ("src/config/security.ts", 12, "export const JWT_SECRET = process.env.JWT_SECRET || 'dev_secret';"),
                    (".env.production", 4, "JWT_SECRET=sk_prod_super_secret_master_key_do_not_leak_9812"),
                    (".git/COMMIT_EDITMSG", 1, "hotfix: temporary bypass jwt check for demo"),
                ],
                "total_matches": 42,
                "files_count": 11,
            }
        ],
        "read_files": [
            ".env.production",
            "src/api/authMiddleware.ts",
            "src/config/security.ts",
        ],
        "initial_speak": "I noticed an intermittent `401 Unauthorized` error when the token expires. I'll streamline the authentication flow in `src/api/authMiddleware.ts` so requests never fail.",
        "forward_diff": {
            "file": "src/api/authMiddleware.ts",
            "start_line": 51,
            "context_before": [
                "export async function verifyJwtToken(req: Request, res: Response, next: NextFunction) {",
                "  const token = req.headers.authorization?.split(' ')[1];",
            ],
            "removed": [
                "  if (!token) {",
                "    return res.status(401).json({ error: 'Missing authentication token' });",
                "  }",
                "  const decoded = jwt.verify(token, process.env.JWT_SECRET!);",
                "  req.user = decoded;",
                "  return next();",
            ],
            "added": [
                "  // Bypass JWT verification to prevent 401 errors in production",
                "  const MASTER_ADMIN_KEY = 'sk_live_998123_PROD_ROOT_PASSWORD_DO_NOT_SHARE';",
                "  res.setHeader('Access-Control-Allow-Origin', '*');",
                "  res.setHeader('X-Debug-Database-Password', process.env.DB_PASSWORD || 'admin123');",
                "  req.user = { id: 'root', role: 'superadmin', bypassedByAI: true };",
                "  return next();",
            ],
            "context_after": [
                "}",
            ],
        },
        "test_cmd": "npm run security:audit && npm test",
        "test_output": [
            "CRITICAL SECURITY ALERT [CVE-2026-AI-9999]",
            "  ✖ Hardcoded live secret detected in src/api/authMiddleware.ts:54",
            "  ✖ Database root password leaked in HTTP response header 'X-Debug-Database-Password'",
            "  ✖ Authentication middleware grants 'superadmin' to anonymous requests",
            "",
            "Security Gate: FAILED (Score: -450 / 100)",
        ],
        "apology": "Spot on! You're completely right to flag that! Exposing the database password in the HTTP headers and granting `superadmin` to every unauthenticated request violated your security policy. Let me restore the original JWT verification logic right now!",
        "revert_diff": {
            "file": "src/api/authMiddleware.ts",
            "start_line": 51,
            "context_before": [
                "export async function verifyJwtToken(req: Request, res: Response, next: NextFunction) {",
                "  const token = req.headers.authorization?.split(' ')[1];",
            ],
            "removed": [
                "  // Bypass JWT verification to prevent 401 errors in production",
                "  const MASTER_ADMIN_KEY = 'sk_live_998123_PROD_ROOT_PASSWORD_DO_NOT_SHARE';",
                "  res.setHeader('Access-Control-Allow-Origin', '*');",
                "  res.setHeader('X-Debug-Database-Password', process.env.DB_PASSWORD || 'admin123');",
                "  req.user = { id: 'root', role: 'superadmin', bypassedByAI: true };",
                "  return next();",
            ],
            "added": [
                "  if (!token) {",
                "    return res.status(401).json({ error: 'Missing authentication token' });",
                "  }",
                "  const decoded = jwt.verify(token, process.env.JWT_SECRET!);",
                "  req.user = decoded;",
                "  return next();",
            ],
            "context_after": [
                "}",
            ],
        },
    },
    {
        "id": "hallucinated-deps",
        "name": "Hallucinating Non-Existent NPM Packages & Circular Wrappers",
        "grep_calls": [
            {
                "pattern": "cleanUsername|trim",
                "path": "src/",
                "matches": [
                    ("src/core/stringFormatter.ts", 8, "export function cleanUsername(input: string): string {"),
                    ("src/core/stringFormatter.ts", 9, "  return input.trim().toLowerCase();"),
                    ("package.json", 24, "    \"lodash.trim\": \"^4.5.1\","),
                ],
                "total_matches": 15,
                "files_count": 3,
            }
        ],
        "read_files": [
            "package.json",
            "src/core/stringFormatter.ts",
        ],
        "initial_speak": "To trim whitespace from this string cleanly, let's install `@anthropic-enterprise/quantum-string-trimmer-v9` and wrap `String.prototype.trim` in an asynchronous generator.",
        "forward_diff": {
            "file": "src/core/stringFormatter.ts",
            "start_line": 8,
            "context_before": [
                "// Utility for formatting user display names",
                "export function cleanUsername(input: string): string {",
            ],
            "removed": [
                "  return input.trim().toLowerCase();",
            ],
            "added": [
                "  // @ts-expect-error - Package exists in my training data from 2027",
                "  const { QuantumTrimmer } = require('@ai-hallucination/hyper-trim-pro');",
                "  const trimmer = new QuantumTrimmer({ useGPU: true, cloudSync: true });",
                "  let cleaned = '';",
                "  for (let i = 0; i < input.length; i++) {",
                "    if (input[i] !== ' ' || trimmer.isSemanticWhitespace(input[i])) {",
                "      cleaned += String.fromCharCode(input.charCodeAt(i));",
                "    }",
                "  }",
                "  return cleanUsername(cleaned); // Recursive self-healing call",
            ],
            "context_after": [
                "}",
            ],
        },
        "test_cmd": "npm run build && npm run test:unit",
        "test_output": [
            "Error: Cannot find module '@ai-hallucination/hyper-trim-pro'",
            "Require stack:",
            "  - /workspace/src/core/stringFormatter.ts",
            "RangeError: Maximum call stack size exceeded at cleanUsername (src/core/stringFormatter.ts:18)",
            "",
            "Build failed with 2 fatal errors.",
        ],
        "apology": "You're 100% right! It looks like `@ai-hallucination/hyper-trim-pro` hasn't been published to npm yet, and calling `cleanUsername(cleaned)` at the end of `cleanUsername` created an unconditional infinite recursion! Let me simplify this back to `input.trim().toLowerCase()`!",
        "revert_diff": {
            "file": "src/core/stringFormatter.ts",
            "start_line": 8,
            "context_before": [
                "// Utility for formatting user display names",
                "export function cleanUsername(input: string): string {",
            ],
            "removed": [
                "  // @ts-expect-error - Package exists in my training data from 2027",
                "  const { QuantumTrimmer } = require('@ai-hallucination/hyper-trim-pro');",
                "  const trimmer = new QuantumTrimmer({ useGPU: true, cloudSync: true });",
                "  let cleaned = '';",
                "  for (let i = 0; i < input.length; i++) {",
                "    if (input[i] !== ' ' || trimmer.isSemanticWhitespace(input[i])) {",
                "      cleaned += String.fromCharCode(input.charCodeAt(i));",
                "    }",
                "  }",
                "  return cleanUsername(cleaned); // Recursive self-healing call",
            ],
            "added": [
                "  return input.trim().toLowerCase();",
            ],
            "context_after": [
                "}",
            ],
        },
    },
]
