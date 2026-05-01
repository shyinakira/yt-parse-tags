import { motion } from "framer-motion"

function sleep(ms: number) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

export default function SuggestedTags({ tags, setStringTags }: { tags: string, setStringTags: (newStringTags: string) => void }) {
    let tagsList = tags.split(",")
    return (
        <div 
            className="col-span-2 row-span-3 self-start flex flex-wrap gap-2 pb-4 opacity-75 duration-200 hover:opacity-100 cursor-pointer max-h-30 opacity-gradient"
            onClick={() => setStringTags(tags)}
        >
            {tagsList.map((tag, index) => (
                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.3, delay: index * 0.03 }}
                    key={index} 
                    className="bg-grad-bright text-xs text-white px-2 py-1 rounded-xl shadow-[5px_6px_10px_rgba(0,0,0,0.1)]">
                    {tag}
                </motion.div>
                )
            )}
        </div>
    )
}