import React from 'react'
import { Plus, Search, Filter, Palette, Code, Megaphone, TrendingUp, Bug, Briefcase } from 'lucide-react'
import TeamCard from '../components/Teams/TeamCard'

const Teams = () => {
    const teams = [
        {
            name: 'Product Design',
            description: 'Responsible for the UI/UX and overall visual design of all products.',
            icon: Palette,
            projectCount: 4,
            members: ['Sarah', 'John', 'Emma', 'David', 'Lisa', 'Alex', 'Tom', 'Maria'],
            iconColor: 'text-blue-600',
            iconBg: 'bg-blue-50',
            badgeColor: 'text-blue-600',
            badgeBg: 'bg-blue-100/50'
        },
        {
            name: 'Engineering',
            description: 'Building core infrastructure and developing new features across platforms.',
            icon: Code,
            projectCount: 12,
            members: ['Michael', 'Jessica', 'Steve', 'Rachel', 'Ben', 'Chris', 'Anna', 'Lucas', 'Oliver', 'Sophie', 'Jack', 'Mia', 'Leo', 'Zoe', 'Noah', 'Ava', 'Mason', 'Ella', 'James', 'Harper', 'Benjamin', 'Evelyn', 'William', 'Emily', 'Alexander', 'Abigail', 'Michael', 'Madison'],
            iconColor: 'text-purple-600',
            iconBg: 'bg-purple-50',
            badgeColor: 'text-purple-600',
            badgeBg: 'bg-purple-100/50'
        },
        {
            name: 'Marketing',
            description: 'Focusing on growth strategies, content creation, and brand outreach.',
            icon: Megaphone,
            projectCount: 3,
            members: ['Ethan', 'Chloe', 'Ryan', 'Grace', 'Daniel'],
            iconColor: 'text-green-600',
            iconBg: 'bg-green-50',
            badgeColor: 'text-green-600',
            badgeBg: 'bg-green-100/50'
        },
        {
            name: 'Growth & Analytics',
            description: 'Analyzing user data to drive product-led growth and retention.',
            icon: TrendingUp,
            projectCount: 2,
            members: ['Samuel', 'Victoria', 'Henry', 'Lily', 'Sebastian', 'Mila', 'Aria'],
            iconColor: 'text-orange-600',
            iconBg: 'bg-orange-50',
            badgeColor: 'text-orange-600',
            badgeBg: 'bg-orange-100/50'
        },
        {
            name: 'QA & Testing',
            description: 'Ensuring product quality through rigorous manual and automated testing.',
            icon: Bug,
            projectCount: 6,
            members: ['Owen', 'Scarlett', 'Wyatt', 'Hazel', 'Nathan', 'Penelope', 'Gabriel', 'Luna', 'Caleb'],
            iconColor: 'text-red-600',
            iconBg: 'bg-red-50',
            badgeColor: 'text-red-600',
            badgeBg: 'bg-red-100/50'
        },
        {
            name: 'Product Management',
            description: 'Defining product strategy and managing roadmaps across all departments.',
            icon: Briefcase,
            projectCount: 8,
            members: ['Isaac', 'Ellie', 'Andrew', 'Stella', 'Julian', 'Violet'],
            iconColor: 'text-yellow-600',
            iconBg: 'bg-yellow-50',
            badgeColor: 'text-yellow-600',
            badgeBg: 'bg-yellow-100/50'
        }
    ]

    return (
        <div className="flex flex-col gap-10">
            {/* Header */}
            <div className="flex items-center justify-between">
                <div>
                    <h1 className="text-3xl font-bold text-primary-deep tracking-tight">Teams</h1>
                    <p className="text-slate-500 mt-2 font-medium">Collaborate and manage your team members.</p>
                </div>
                <button
                    className="flex items-center gap-2 bg-primary-deep text-white px-6 py-3 rounded-lg font-bold text-sm shadow-[0_4px_14px_0_rgba(0,0,128,0.2)] hover:shadow-[0_6px_20px_0_rgba(255,153,51,0.3)] hover:bg-gradient-to-r hover:from-primary-deep hover:to-accent-saffron transition-all">
                    <Plus className="h-5 w-5" />
                    Create team
                </button>
            </div>

            {/* Search & Filter */}
            <div className="flex items-center gap-4">
                <div className="flex-1 relative group">
                    <Search className="absolute left-4 top-1/2 -translate-y-1/2 h-5 w-5 text-gray-400 group-focus-within:text-primary-deep transition-colors" />
                    <input
                        type="text"
                        placeholder="Find a team..."
                        className="w-full bg-white border border-gray-100 rounded-2xl py-3.5 pl-12 pr-4 text-sm focus:outline-none focus:ring-2 focus:ring-primary-deep/10 focus:border-primary-deep transition-all shadow-sm"
                    />
                </div>
                <button className="flex items-center gap-2 bg-white px-6 py-3.5 rounded-2xl border border-gray-100 shadow-sm text-sm font-bold text-gray-800 hover:bg-gray-50 transition-all">
                    <Filter className="h-5 w-5 text-gray-400" />
                    Filter
                </button>
            </div>

            {/* Teams Grid */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 mb-10">
                {teams.map((team, index) => (
                    <TeamCard key={index} {...team} />
                ))}
            </div>
        </div>
    )
}

export default Teams
