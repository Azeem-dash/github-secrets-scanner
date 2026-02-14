'use client';

import { api, Organization, ScanResult } from '@/lib/api';
import { Activity, AlertTriangle, CheckCircle, Clock, Shield, TrendingUp } from 'lucide-react';
import { useEffect, useState } from 'react';

export default function Dashboard() {
    const [activeTab, setActiveTab] = useState<'overview' | 'scans' | 'orgs'>('overview');
    const [scans, setScans] = useState<ScanResult[]>([]);
    const [orgs, setOrgs] = useState<Organization[]>([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        loadData();
    }, []);

    const loadData = async () => {
        setLoading(true);
        try {
            const [scansData, orgsData] = await Promise.all([
                api.getRecentScans(),
                api.getOrganizations(),
            ]);
            setScans(scansData);
            setOrgs(orgsData);
        } catch (error) {
            console.error('Failed to load data:', error);
        } finally {
            setLoading(false);
        }
    };

    const stats = {
        totalScans: scans.length,
        flaggedPRs: scans.filter(s => s.status === 'flagged').length,
        cleanPRs: scans.filter(s => s.status === 'clean').length,
        criticalFindings: scans.reduce((acc, s) => acc + s.findings.filter(f => f.severity === 'high').length, 0),
    };

    return (
        <div className="min-h-screen bg-gradient-to-br from-gray-50 via-blue-50 to-gray-100">
            {/* Header */}
            <header className="bg-white border-b border-gray-200 sticky top-0 z-50 backdrop-blur-sm bg-white/90">
                <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">
                    <div className="flex items-center space-x-3">
                        <Shield className="w-8 h-8 text-blue-600" />
                        <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                            SecretGuard.io
                        </h1>
                    </div>
                    <div className="flex items-center space-x-4">
                        <div className="px-4 py-2 rounded-full bg-green-100 text-green-700 text-sm font-medium flex items-center space-x-2">
                            <Activity className="w-4 h-4" />
                            <span>System Active</span>
                        </div>
                        <button className="px-4 py-2 rounded-lg border border-gray-300 hover:bg-gray-50 font-medium text-sm">
                            Settings
                        </button>
                    </div>
                </div>
            </header>

            <div className="max-w-7xl mx-auto px-6 py-8">
                {/* Stats Cards */}
                <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
                    <StatCard
                        icon={<Activity className="w-6 h-6" />}
                        label="Total Scans (7d)"
                        value={stats.totalScans}
                        trend="+12%"
                        color="blue"
                    />
                    <StatCard
                        icon={<AlertTriangle className="w-6 h-6" />}
                        label="Flagged PRs"
                        value={stats.flaggedPRs}
                        trend="-8%"
                        color="yellow"
                    />
                    <StatCard
                        icon={<CheckCircle className="w-6 h-6" />}
                        label="Clean PRs"
                        value={stats.cleanPRs}
                        trend="+15%"
                        color="green"
                    />
                    <StatCard
                        icon={<Shield className="w-6 h-6" />}
                        label="Critical Issues"
                        value={stats.criticalFindings}
                        trend="-20%"
                        color="red"
                    />
                </div>

                {/* Tabs */}
                <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
                    <div className="border-b border-gray-200 px-6">
                        <nav className="flex space-x-8">
                            {['overview', 'scans', 'orgs'].map((tab) => (
                                <button
                                    key={tab}
                                    onClick={() => setActiveTab(tab as any)}
                                    className={`py-4 px-1 border-b-2 font-medium text-sm transition-colors ${activeTab === tab
                                            ? 'border-blue-600 text-blue-600'
                                            : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                                        }`}
                                >
                                    {tab.charAt(0).toUpperCase() + tab.slice(1)}
                                </button>
                            ))}
                        </nav>
                    </div>

                    <div className="p-6">
                        {loading ? (
                            <LoadingState />
                        ) : (
                            <>
                                {activeTab === 'overview' && <OverviewTab scans={scans} />}
                                {activeTab === 'scans' && <ScansTab scans={scans} />}
                                {activeTab === 'orgs' && <OrgsTab orgs={orgs} />}
                            </>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
}

function StatCard({ icon, label, value, trend, color }: any) {
    const colorMap: any = {
        blue: 'bg-blue-100 text-blue-600',
        yellow: 'bg-yellow-100 text-yellow-600',
        green: 'bg-green-100 text-green-600',
        red: 'bg-red-100 text-red-600',
    };

    return (
        <div className="bg-white rounded-xl p-6 border border-gray-200 hover:shadow-lg transition-all duration-200">
            <div className="flex items-center justify-between mb-4">
                <div className={`p-3 rounded-lg ${colorMap[color]}`}>{icon}</div>
                <span className="text-sm font-medium text-green-600 flex items-center">
                    <TrendingUp className="w-4 h-4 mr-1" />
                    {trend}
                </span>
            </div>
            <div className="text-3xl font-bold text-gray-900 mb-1">{value}</div>
            <div className="text-sm text-gray-500">{label}</div>
        </div>
    );
}

function LoadingState() {
    return (
        <div className="flex items-center justify-center py-12">
            <div className="animate-spin rounded-full h-12 w-12 border-4 border-blue-600 border-t-transparent"></div>
        </div>
    );
}

function OverviewTab({ scans }: { scans: ScanResult[] }) {
    return (
        <div className="space-y-6">
            <h3 className="text-lg font-bold text-gray-900">Recent Activity</h3>
            <div className="space-y-3">
                {scans.slice(0, 5).map((scan, idx) => (
                    <div
                        key={idx}
                        className="flex items-center justify-between p-4 rounded-lg border border-gray-200 hover:border-blue-300 hover:bg-blue-50/50 transition-all"
                    >
                        <div className="flex items-center space-x-4">
                            {scan.status === 'clean' ? (
                                <CheckCircle className="w-5 h-5 text-green-600" />
                            ) : (
                                <AlertTriangle className="w-5 h-5 text-yellow-600" />
                            )}
                            <div>
                                <p className="font-medium text-gray-900">{scan.repo}</p>
                                <p className="text-sm text-gray-500">PR #{scan.pr_number}</p>
                            </div>
                        </div>
                        <div className="text-sm text-gray-500 flex items-center">
                            <Clock className="w-4 h-4 mr-1" />
                            {new Date(scan.timestamp).toLocaleTimeString()}
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
}

function ScansTab({ scans }: { scans: ScanResult[] }) {
    return (
        <div className="overflow-x-auto">
            <table className="w-full">
                <thead className="bg-gray-50 border-b border-gray-200">
                    <tr>
                        <th className="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Status</th>
                        <th className="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Repository</th>
                        <th className="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">PR</th>
                        <th className="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Findings</th>
                        <th className="px-6 py-3 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Time</th>
                    </tr>
                </thead>
                <tbody className="divide-y divide-gray-200">
                    {scans.map((scan, idx) => (
                        <tr key={idx} className="hover:bg-gray-50 transition-colors">
                            <td className="px-6 py-4">
                                {scan.status === 'clean' ? (
                                    <span className="px-3 py-1 rounded-full bg-green-100 text-green-700 text-xs font-bold">✓ Clean</span>
                                ) : (
                                    <span className="px-3 py-1 rounded-full bg-yellow-100 text-yellow-700 text-xs font-bold">⚠ Flagged</span>
                                )}
                            </td>
                            <td className="px-6 py-4 font-medium text-gray-900">{scan.repo}</td>
                            <td className="px-6 py-4 text-gray-600">#{scan.pr_number}</td>
                            <td className="px-6 py-4">
                                {scan.findings.length > 0 ? (
                                    <span className="text-red-600 font-medium">{scan.findings.length} issue(s)</span>
                                ) : (
                                    <span className="text-gray-400">—</span>
                                )}
                            </td>
                            <td className="px-6 py-4 text-sm text-gray-500">
                                {new Date(scan.timestamp).toLocaleString()}
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
}

function OrgsTab({ orgs }: { orgs: Organization[] }) {
    return (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {orgs.map((org, idx) => (
                <div
                    key={idx}
                    className="p-6 rounded-xl border-2 border-gray-200 hover:border-blue-400 hover:shadow-lg transition-all duration-200 bg-gradient-to-br from-white to-gray-50"
                >
                    <div className="flex items-center justify-between mb-4">
                        <h3 className="text-xl font-bold text-gray-900">{org.name}</h3>
                        <span className={`px-3 py-1 rounded-full text-xs font-bold ${org.plan === 'Pro' ? 'bg-blue-100 text-blue-700' : 'bg-gray-100 text-gray-700'
                            }`}>
                            {org.plan}
                        </span>
                    </div>
                    <div className="space-y-2 text-sm text-gray-600">
                        <p><span className="font-medium">Repositories:</span> {org.repos}</p>
                        <p><span className="font-medium">Status:</span> <span className="text-green-600 font-bold">{org.status}</span></p>
                    </div>
                    <button className="mt-4 w-full py-2 rounded-lg border-2 border-gray-200 hover:border-blue-600 hover:text-blue-600 font-medium text-sm transition-colors">
                        Manage Organization
                    </button>
                </div>
            ))}
        </div>
    );
}
