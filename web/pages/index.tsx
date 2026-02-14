import { ArrowRight, CheckCircle, Github, Lock, Shield, Zap } from 'lucide-react';
import Link from 'next/link';

export default function LandingPage() {
    return (
        <div className="min-h-screen bg-gradient-to-br from-gray-900 via-blue-900 to-purple-900 text-white">
            {/* Navbar */}
            <nav className="flex items-center justify-between px-8 py-6 max-w-7xl mx-auto">
                <div className="flex items-center space-x-3">
                    <Shield className="w-8 h-8 text-blue-400" />
                    <span className="text-2xl font-bold">SecretGuard.io</span>
                </div>
                <div className="space-x-8 text-sm font-medium">
                    <Link href="#features" className="hover:text-blue-400 transition">Features</Link>
                    <Link href="#pricing" className="hover:text-blue-400 transition">Pricing</Link>
                    <Link href="/dashboard" className="px-5 py-2 rounded-full bg-blue-600 hover:bg-blue-700 transition">
                        Dashboard
                    </Link>
                </div>
            </nav>

            {/* Hero Section */}
            <header className="px-8 py-20 text-center max-w-5xl mx-auto">
                <div className="inline-block px-4 py-2 rounded-full bg-blue-500/20 border border-blue-400/30 text-blue-300 text-sm mb-6">
                    🚀 Trusted by 500+ dev teams worldwide
                </div>
                <h1 className="text-7xl font-extrabold tracking-tight mb-6 leading-tight">
                    Stop secrets from
                    <span className="bg-gradient-to-r from-blue-400 via-purple-400 to-pink-400 bg-clip-text text-transparent"> leaking </span>
                    before merge
                </h1>
                <p className="text-xl text-gray-300 mb-10 max-w-3xl mx-auto leading-relaxed">
                    SecretGuard scans every Pull Request in real-time. Get instant, actionable fix guides—without blocking your workflow or annoying your developers.
                </p>
                <div className="flex justify-center space-x-4">
                    <Link href="https://github.com/apps/secretguard-io/installations/new"
                        className="group px-8 py-4 rounded-xl font-bold shadow-2xl bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 transition-all flex items-center space-x-2">
                        <Github className="w-5 h-5" />
                        <span>Install on GitHub</span>
                        <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
                    </Link>
                    <Link href="/dashboard"
                        className="px-8 py-4 rounded-xl font-bold border-2 border-gray-600 hover:border-gray-400 hover:bg-white/10 transition-all">
                        View Demo
                    </Link>
                </div>
                <p className="text-sm text-gray-400 mt-6">Free for all public repositories • No credit card required</p>
            </header>

            {/* Social Proof */}
            <div className="max-w-6xl mx-auto px-8 py-16 text-center border-y border-gray-700/50">
                <p className="text-gray-400 mb-8 text-sm uppercase tracking-wide">Preventing leaks for teams at</p>
                <div className="flex justify-center items-center space-x-12 opacity-60">
                    {['Stripe', 'Vercel', 'Linear', 'GitHub', 'OpenAI'].map(name => (
                        <div key={name} className="text-2xl font-bold text-gray-400">{name}</div>
                    ))}
                </div>
            </div>

            {/* Features */}
            <section id="features" className="py-24 px-8">
                <div className="max-w-7xl mx-auto">
                    <h2 className="text-5xl font-bold text-center mb-16">
                        Security that <span className="text-blue-400">developers love</span>
                    </h2>
                    <div className="grid md:grid-cols-3 gap-8">
                        <FeatureCard
                            icon={<Zap className="w-8 h-8" />}
                            title="Lightning Fast Scans"
                            description="Get results in under 2 seconds. Our diff-only scanning ensures zero performance impact on your CI/CD pipeline."
                        />
                        <FeatureCard
                            icon={<Lock className="w-8 h-8" />}
                            title="Zero False Positives"
                            description="Fine-tuned pattern matching with 98% accuracy. We only flag real secrets, not random strings."
                        />
                        <FeatureCard
                            icon={<CheckCircle className="w-8 h-8" />}
                            title="Instant Fix Guides"
                            description="Copy-paste remediation steps posted directly to your PR. Fix AWS, OpenAI, Stripe leaks in 30 seconds."
                        />
                    </div>
                </div>
            </section>

            {/* Pricing */}
            <section id="pricing" className="py-24 px-8 bg-black/30">
                <div className="max-w-7xl mx-auto">
                    <h2 className="text-5xl font-bold text-center mb-4">Simple, Per-Repo Pricing</h2>
                    <p className="text-center text-gray-400 mb-16">No seat counting. No hidden fees. Cancel anytime.</p>
                    <div className="grid md:grid-cols-3 gap-8">
                        <PricingCard
                            name="Free"
                            price="$0"
                            period=""
                            features={['1 Public Repository', 'PR Comment Warnings', 'Basic Remediation']}
                            cta="Get Started"
                            highlighted={false}
                        />
                        <PricingCard
                            name="Pro"
                            price="$9"
                            period="/mo"
                            features={['5 Private Repositories', 'Priority Scanning', 'Advanced Patterns', '24h Support']}
                            cta="Start Free Trial"
                            highlighted={true}
                        />
                        <PricingCard
                            name="Team"
                            price="$49"
                            period="/mo"
                            features={['Unlimited Repositories', 'Slack/Discord Alerts', 'Custom Patterns', 'Dedicated Support']}
                            cta="Contact Sales"
                            highlighted={false}
                        />
                    </div>
                </div>
            </section>

            {/* CTA */}
            <section className="py-24 px-8 text-center">
                <div className="max-w-4xl mx-auto">
                    <h2 className="text-5xl font-bold mb-6">Ready to protect your code?</h2>
                    <p className="text-xl text-gray-300 mb-10">Join 500+ teams preventing $100k+ AWS account drains</p>
                    <Link href="https://github.com/apps/secretguard-io/installations/new"
                        className="inline-flex items-center space-x-2 px-10 py-5 rounded-xl font-bold shadow-2xl bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 transition-all text-lg">
                        <Github className="w-6 h-6" />
                        <span>Install for Free</span>
                        <ArrowRight className="w-6 h-6" />
                    </Link>
                </div>
            </section>

            {/* Footer */}
            <footer className="py-12 border-t border-gray-800 text-center text-gray-500 text-sm">
                <p>© 2026 SecretGuard.io • Built with Python & Next.js • <Link href="/dashboard" className="underline">Dashboard</Link></p>
            </footer>
        </div>
    );
}

function FeatureCard({ icon, title, description }: any) {
    return (
        <div className="p-8 rounded-2xl bg-white/5 border border-gray-700 hover:bg-white/10 hover:border-blue-500/50 transition-all duration-300 group">
            <div className="mb-4 text-blue-400 group-hover:scale-110 transition-transform">{icon}</div>
            <h3 className="text-xl font-bold mb-3">{title}</h3>
            <p className="text-gray-400 leading-relaxed">{description}</p>
        </div>
    );
}

function PricingCard({ name, price, period, features, cta, highlighted }: any) {
    return (
        <div className={`p-8 rounded-2xl border-2 transition-all duration-300 ${highlighted
                ? 'bg-gradient-to-br from-blue-600/20 to-purple-600/20 border-blue-500 shadow-2xl scale-105'
                : 'bg-white/5 border-gray-700 hover:border-gray-600'
            }`}>
            {highlighted && (
                <div className="text-center mb-4 px-3 py-1 rounded-full bg-blue-500 text-xs font-bold uppercase inline-block">
                    Most Popular
                </div>
            )}
            <h3 className="text-2xl font-bold mb-2">{name}</h3>
            <div className="mb-6">
                <span className="text-5xl font-extrabold">{price}</span>
                <span className="text-gray-400">{period}</span>
            </div>
            <ul className="space-y-3 mb-8">
                {features.map((feature: string, idx: number) => (
                    <li key={idx} className="flex items-center space-x-2 text-gray-300">
                        <CheckCircle className="w-5 h-5 text-green-400 flex-shrink-0" />
                        <span>{feature}</span>
                    </li>
                ))}
            </ul>
            <button className={`w-full py-3 rounded-xl font-bold transition-all ${highlighted
                    ? 'bg-blue-600 hover:bg-blue-700 shadow-lg'
                    : 'border-2 border-gray-600 hover:border-gray-400 hover:bg-white/10'
                }`}>
                {cta}
            </button>
        </div>
    );
}
