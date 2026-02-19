import React from 'react';
import { Play } from 'lucide-react';

const Hero = () => {
    return (
        <section className="pt-40 pb-20 relative overflow-hidden bg-[#FFFBF5]" id="home">
            {/* Ashoka Chakra Background */}
            <div className="absolute top-[50px] left-1/2 -translate-x-1/2 w-[700px] h-[700px] opacity-[0.12] z-0">
                <svg viewBox="0 0 200 200" className="w-full h-full" style={{ filter: 'blur(0.5px)' }}>
                    <defs>
                        {/* Gradient for the chakra */}
                        <linearGradient id="chakraGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" style={{ stopColor: '#000080', stopOpacity: 1 }} />
                            <stop offset="50%" style={{ stopColor: '#FF9933', stopOpacity: 0.6 }} />
                            <stop offset="100%" style={{ stopColor: '#128807', stopOpacity: 0.4 }} />
                        </linearGradient>
                    </defs>

                    {/* Outer Circle */}
                    <circle cx="100" cy="100" r="95" fill="none" stroke="url(#chakraGradient)" strokeWidth="1.5" />
                    <circle cx="100" cy="100" r="85" fill="none" stroke="url(#chakraGradient)" strokeWidth="1" />

                    {/* Center Circle */}
                    <circle cx="100" cy="100" r="15" fill="none" stroke="url(#chakraGradient)" strokeWidth="1.5" />

                    {/* 24 Spokes */}
                    {[...Array(24)].map((_, i) => {
                        const angle = (i * 15 - 90) * (Math.PI / 180);
                        const x1 = 100 + 15 * Math.cos(angle);
                        const y1 = 100 + 15 * Math.sin(angle);
                        const x2 = 100 + 85 * Math.cos(angle);
                        const y2 = 100 + 85 * Math.sin(angle);
                        return (
                            <line
                                key={i}
                                x1={x1}
                                y1={y1}
                                x2={x2}
                                y2={y2}
                                stroke="url(#chakraGradient)"
                                strokeWidth="1"
                            />
                        );
                    })}
                </svg>
            </div>

            <div className="max-w-[1280px] mx-auto px-8 flex flex-col items-center text-center relative z-10">
                <div className="bg-accent-saffron/10 text-accent-saffron text-[0.75rem] font-bold px-4 py-1.5 rounded-full tracking-wider mb-6">
                    EMPOWERING ATMANIRBHAR DEVELOPERS
                </div>

                <h1 className="text-6xl md:text-[5.5rem] font-extrabold leading-[1.1] text-primary-deep mb-6 tracking-tight">
                    Centralized Project Tracking <br />
                    <span className="text-primary-deep">Platform</span>
                </h1>

                <p className="text-xl text-slate-500 max-w-[600px] mb-10 font-normal">
                    Modernizing digital governance and enterprise workflows with high-fidelity tracking built for India's technological leap.
                </p>

                <div className="flex gap-5 mb-20 flex-wrap justify-center">
                    <button className="bg-linear-to-br from-accent-saffron to-orange-400 text-white px-9 py-4 rounded-lg font-bold text-lg shadow-[0_10px_25px_-5px_rgba(255,153,51,0.4)]">
                        Start Tracking for Free
                    </button>


                    <button className="bg-white text-primary-deep border-2 border-primary-deep px-9 py-4 rounded-lg font-bold text-lg flex items-center gap-3">
                        <Play className="w-5 h-5 fill-primary-deep" />
                        Watch Agile Demo
                    </button>
                </div>

                {/* Kanban Board Mockup */}
                <div className="w-full max-w-[1000px] bg-white rounded-xl flex overflow-hidden border border-primary-deep/10 text-left shadow-premium">
                    <div className="w-[200px] bg-slate-50 border-r border-primary-deep/5 p-6 hidden sm:block">
                        <div className="flex gap-3 mb-8">
                            <div className="w-8 h-8 bg-primary-deep rounded flex items-center justify-center text-white font-extrabold text-sm">T</div>
                            <div className="flex flex-col">
                                <div className="text-[0.75rem] font-bold text-primary-deep leading-tight">Bharat Digital Stack</div>
                                <div className="text-[0.6rem] text-slate-400">Software Project</div>
                            </div>
                        </div>
                        <nav className="flex flex-col gap-2">
                            <div className="text-[0.75rem] font-semibold text-primary-deep bg-primary-deep/5 px-3 py-2 rounded-md">Kanban Board</div>
                            <div className="text-[0.75rem] font-semibold text-slate-500 px-3 py-2 rounded-md">Backlog</div>
                            <div className="text-[0.75rem] font-semibold text-slate-500 px-3 py-2 rounded-md">Burndown Chart</div>
                            <div className="text-[0.75rem] font-semibold text-slate-500 px-3 py-2 rounded-md">Settings</div>
                        </nav>
                    </div>

                    <div className="flex-1 p-6">
                        <div className="flex justify-between items-center mb-8 border-b border-primary-deep/5 pb-4">
                            <div className="text-[0.75rem] font-semibold text-slate-500">
                                Active Sprint: <span className="text-slate-900 bg-slate-100 px-2 py-0.5 rounded ml-1">QA_RELEASE</span>
                            </div>
                            <div className="flex items-center gap-2">
                                <div className="w-7 h-7 rounded-full text-white text-[0.65rem] font-bold flex items-center justify-center bg-accent-saffron">AK</div>
                                <div className="w-7 h-7 rounded-full text-white text-[0.65rem] font-bold flex items-center justify-center bg-accent-green">RV</div>
                                <div className="w-7 h-7 rounded-full text-white text-[0.65rem] font-bold flex items-center justify-center bg-primary-deep">SN</div>
                                <button className="bg-primary-deep text-white text-[0.7rem] font-bold px-3 py-1.5 rounded ml-2">Complete Sprint</button>
                            </div>
                        </div>

                        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                            <div className="flex flex-col gap-4">
                                <div className="text-[0.7rem] font-extrabold text-slate-400 flex items-center gap-2 uppercase tracking-wider">
                                    To Do <span className="bg-slate-100 px-1.5 py-0.5 rounded-full text-[0.65rem] normal-case font-semibold">1</span>
                                </div>
                                <div className="bg-white border border-primary-deep/5 rounded-lg p-3 shadow-sm">
                                    <div className="bg-red-100 text-red-500 text-[0.55rem] font-extrabold px-1.5 py-0.5 rounded mb-2 inline-block">CRITICAL</div>
                                    <div className="float-right text-[0.6rem] text-slate-400 font-semibold uppercase">NL-203</div>
                                    <div className="text-[0.8rem] font-semibold text-slate-900 mb-3 leading-snug">Fix UPI Latency Spike in Production</div>
                                    <div className="flex justify-between items-center">
                                        <span className="text-sm">⚠️</span>
                                        <div className="w-5 h-5 rounded-full bg-slate-200 text-slate-500 text-[0.5rem] font-bold flex items-center justify-center uppercase">AM</div>
                                    </div>
                                </div>
                                <div className="bg-white border border-primary-deep/5 rounded-lg p-3 shadow-sm">
                                    <div className="bg-blue-100 text-blue-500 text-[0.55rem] font-extrabold px-1.5 py-0.5 rounded mb-2 inline-block uppercase">Medium</div>
                                    <div className="float-right text-[0.6rem] text-slate-400 font-semibold uppercase">NL-210</div>
                                    <div className="text-[0.8rem] font-semibold text-slate-900 mb-3 leading-snug">Mobile App Dark Mode Support</div>
                                    <div className="flex justify-between items-center">
                                        <span className="text-sm">🟦</span>
                                        <div className="w-5 h-5 rounded-full bg-slate-200 text-slate-500 text-[0.5rem] font-bold flex items-center justify-center uppercase">JD</div>
                                    </div>
                                </div>
                            </div>

                            <div className="flex flex-col gap-4">
                                <div className="text-[0.7rem] font-extrabold text-slate-400 flex items-center gap-2 uppercase tracking-wider">
                                    In Progress <span className="bg-slate-100 px-1.5 py-0.5 rounded-full text-[0.65rem] normal-case font-semibold">2</span>
                                </div>
                                <div className="bg-white border border-primary-deep/5 rounded-lg p-3 shadow-sm">
                                    <div className="bg-blue-50 text-blue-600 text-[0.55rem] font-extrabold px-1.5 py-0.5 rounded mb-2 inline-block uppercase">Agni</div>
                                    <div className="float-right text-[0.6rem] text-slate-400 font-semibold uppercase">NL-184</div>
                                    <div className="text-[0.8rem] font-semibold text-slate-900 mb-3 leading-snug">Aadhaar Vault Migration Phase 2</div>
                                    <div className="flex justify-between items-center">
                                        <span className="text-sm">📈</span>
                                        <div className="w-5 h-5 rounded-full bg-slate-200 text-slate-500 text-[0.5rem] font-bold flex items-center justify-center uppercase">RK</div>
                                    </div>
                                </div>
                                <div className="bg-white border border-primary-deep/5 rounded-lg p-3 shadow-sm">
                                    <div className="bg-blue-50 text-blue-600 text-[0.55rem] font-extrabold px-1.5 py-0.5 rounded mb-2 inline-block uppercase">Agni</div>
                                    <div className="float-right text-[0.6rem] text-slate-400 font-semibold uppercase">NL-198</div>
                                    <div className="text-[0.8rem] font-semibold text-slate-900 mb-3 leading-snug">Implement Local Language Packs</div>
                                    <div className="flex justify-between items-center">
                                        <span className="text-sm">🛠️</span>
                                        <div className="w-5 h-5 rounded-full bg-slate-200 text-slate-500 text-[0.5rem] font-bold flex items-center justify-center uppercase">KN</div>
                                    </div>
                                </div>
                            </div>

                            <div className="flex flex-col gap-4">
                                <div className="text-[0.7rem] font-extrabold text-slate-400 flex items-center gap-2 uppercase tracking-wider">
                                    Done <span className="bg-slate-100 px-1.5 py-0.5 rounded-full text-[0.65rem] normal-case font-semibold">11</span>
                                </div>
                                <div className="bg-white border border-primary-deep/5 rounded-lg p-3 shadow-sm">
                                    <div className="bg-green-50 text-green-500 text-[0.55rem] font-extrabold px-1.5 py-0.5 rounded mb-2 inline-block uppercase">Remote</div>
                                    <div className="float-right text-[0.6rem] text-slate-400 font-semibold uppercase">NL-164</div>
                                    <div className="text-[0.8rem] font-semibold text-slate-900 mb-3 leading-snug">GST Calculator Service Optimization</div>
                                    <div className="flex justify-between items-center">
                                        <span className="text-sm">✅</span>
                                        <div className="w-5 h-5 rounded-full bg-slate-200 text-slate-500 text-[0.5rem] font-bold flex items-center justify-center uppercase">AB</div>
                                    </div>
                                </div>
                                <div className="bg-white border border-primary-deep/5 rounded-lg p-3 shadow-sm">
                                    <div className="bg-green-50 text-green-500 text-[0.55rem] font-extrabold px-1.5 py-0.5 rounded mb-2 inline-block uppercase">Remote</div>
                                    <div className="float-right text-[0.6rem] text-slate-400 font-semibold uppercase">NL-122</div>
                                    <div className="text-[0.8rem] font-semibold text-slate-900 mb-3 leading-snug">Onboarding Documentation Update</div>
                                    <div className="flex justify-between items-center">
                                        <span className="text-sm">📄</span>
                                        <div className="w-5 h-5 rounded-full bg-slate-200 text-slate-500 text-[0.5rem] font-bold flex items-center justify-center uppercase">RP</div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    );
};

export default Hero;
