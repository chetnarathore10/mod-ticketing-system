import React from 'react'
import { ChevronRight } from 'lucide-react'

const TeamCard = ({ name, description, icon: Icon, projectCount, members, iconColor, iconBg }) => {
    return (
        <div className="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm hover:shadow-md transition-all cursor-pointer group flex flex-col gap-6">
            <div className="flex items-start justify-between">
                <div className={`w-12 h-12 ${iconBg} rounded-xl flex items-center justify-center transition-transform group-hover:scale-110 shadow-sm`}>
                    <Icon className={`h-6 w-6 ${iconColor}`} />
                </div>
                <span className="text-[10px] font-bold px-2 py-1 rounded uppercase tracking-wider bg-accent-saffron/10 text-accent-saffron">
                    {projectCount} Active Projects
                </span>
            </div>

            <div className="flex flex-col gap-2">
                <h3 className="text-lg font-bold text-primary-deep">{name}</h3>
                <p className="text-sm text-slate-500 leading-relaxed line-clamp-2">
                    {description}
                </p>
            </div>

            <div className="flex items-center justify-between mt-auto">
                <div className="flex -space-x-2">
                    {members.slice(0, 3).map((seed, index) => (
                        <div key={index} className="h-8 w-8 rounded-full border-2 border-white bg-gray-100 overflow-hidden shadow-sm">
                            <img src={`https://api.dicebear.com/7.x/avataaars/svg?seed=${seed}`} alt="Member" />
                        </div>
                    ))}
                    {members.length > 3 && (
                        <div className="h-8 w-8 rounded-full border-2 border-white bg-primary-deep/10 flex items-center justify-center text-[10px] font-bold text-primary-deep shadow-sm">
                            +{members.length - 3}
                        </div>
                    )}
                </div>

                <button className="text-primary-deep text-xs font-bold flex items-center gap-1 hover:text-accent-saffron transition-colors">
                    View team <ChevronRight className="h-4 w-4" />
                </button>
            </div>
        </div>
    )
}

export default TeamCard
