import React from 'react';
import { Shield, Globe } from 'lucide-react';

const Story = () => {
    return (
        <section className="py-32 bg-[#FAFAFA] bg-[radial-gradient(circle_at_80%_80%,rgba(0,0,128,0.03)_0%,transparent_40%)]" id="about">
            <div className="max-w-[1280px] mx-auto px-8 grid grid-cols-1 lg:grid-cols-2 gap-20 items-center">
                <div className="flex flex-col items-start">
                    <div className="bg-[#E8F5E9] text-accent-green text-[0.75rem] font-bold px-4 py-1.5 rounded-full mb-6">OUR STORY</div>
                    <h2 className="text-5xl font-extrabold text-primary-deep leading-tight mb-8 tracking-tight">
                        A Platform Built for Bharat's <br />
                        Digital Revolution
                    </h2>
                    <p className="text-[1.05rem] text-slate-500 leading-relaxed mb-6 font-normal">
                        Nexus was born out of a simple realization: Indian tech teams are building the future of the global economy, yet they rely on tools that don't understand our unique scale and cultural nuances.
                    </p>
                    <p className="text-[1.05rem] text-slate-500 leading-relaxed mb-10 font-normal">
                        Our "Made In India" mission is more than just a label. We support Bharat's digital growth by providing high-performance infrastructure that handles millions of tickets with sub-second latency, right from the heart of our tech hubs.
                    </p>

                    <div className="flex flex-col sm:flex-row gap-6">
                        <div className="flex items-center gap-2 text-primary-deep font-bold text-sm">
                            <Shield className="w-5 h-5" />
                            <span>MeitY Compliant</span>
                        </div>
                        <div className="flex items-center gap-2 text-primary-deep font-bold text-sm">
                            <Globe className="w-5 h-5" />
                            <span>12+ Indian Languages</span>
                        </div>
                    </div>
                </div>

                <div className="relative">
                    <div className="bg-white p-10 rounded-xl border border-primary-deep/5 shadow-premium flex flex-col gap-8">
                        <div className="flex gap-6 items-start">
                            <div className="w-12 h-12 rounded-full border-2 border-accent-saffron text-accent-saffron font-bold text-xl flex items-center justify-center shrink-0">1</div>
                            <div className="flex flex-col gap-1">
                                <h4 className="text-lg font-bold text-primary-deep">Local Hosting</h4>
                                <p className="text-sm text-slate-500 leading-relaxed">Data residency within Indian borders for maximum security and compliance.</p>
                            </div>
                        </div>
                        <div className="flex gap-6 items-start">
                            <div className="w-12 h-12 rounded-full border-2 border-primary-deep text-primary-deep font-bold text-xl flex items-center justify-center shrink-0">2</div>
                            <div className="flex flex-col gap-1">
                                <h4 className="text-lg font-bold text-primary-deep">Vernacular Interface</h4>
                                <p className="text-sm text-slate-500 leading-relaxed">Collaborate in Hindi, Tamil, Bengali, and more, bridging the gap between tech and operations.</p>
                            </div>
                        </div>
                        <div className="flex gap-6 items-start">
                            <div className="w-12 h-12 rounded-full border-2 border-accent-green text-accent-green font-bold text-xl flex items-center justify-center shrink-0">3</div>
                            <div className="flex flex-col gap-1">
                                <h4 className="text-lg font-bold text-primary-deep">Scalable Pricing</h4>
                                <p className="text-sm text-slate-500 leading-relaxed">Pricing models designed for India—supporting everything from startups to unicorns.</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    );
};

export default Story;
