import {useState} from "react";

function Skills({ skills, newSkillName, setNewSkillName, newProficiency, setNewProficiency, handleAddSkill, handleDeleteSkill }){
    const [confirmingId, setConfirmingId] = useState(null);
    return (
        <div className="bg-white p-6 rounded-lg shadow-md mb-6">
                <h2 className="text-xl font-bold mb-4">My Skills</h2>
                <div className="flex gap-2 mb-4">
                <input
                    type="text"
                    placeholder="Skill name"
                    value={newSkillName}
                    onChange={(e) => setNewSkillName(e.target.value)}
                    className="flex-1 border border-gray-300 rounded px-3 py-2"
                />
                <select
                    value={newProficiency}
                    onChange={(e) => setNewProficiency(e.target.value)}
                    className="border border-gray-300 rounded px-3 py-2"
                >
                    <option value="Beginner">Beginner</option>
                    <option value="Intermediate">Intermediate</option>
                    <option value="Advanced">Advanced</option>
                </select>
                <button 
                    onClick={handleAddSkill}
                    className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
                    >
                        Add Skill
                </button>
                </div>
                <ul className="space-y-2">
                {skills.map((skill) => (
                    <li key={skill.id} className="flex justify-between items-center border-b pb-2">
                        <span>{skill.skill_name} - {skill.proficiency}</span>
                        {confirmingId === skill.id ? (
                            // ===== TRUE SIDE: the modal. This replaces your old Yes/No <span> =====
                            <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
                                <div className="bg-white p-6 rounded-lg shadow-lg max-w-sm w-full mx-4">
                                    <p className="mb-4">Are you sure you want to delete this skill?</p>
                                    <div className="flex justify-end gap-2">
                                        <button
                                            onClick={() => setConfirmingId(null)}
                                            className="px-4 py-2 rounded border border-gray-300 hover:bg-gray-100"
                                        >
                                            Cancel
                                        </button>
                                        <button
                                            onClick={() => { handleDeleteSkill(skill.id); setConfirmingId(null); }}
                                            className="px-4 py-2 rounded bg-red-600 text-white hover:bg-red-700"
                                        >
                                            Delete
                                        </button>
                                    </div>
                                </div>
                            </div>
                        ) : (
                            // ===== FALSE SIDE: your normal Delete button. Leave it as it is =====
                            <button
                                onClick={() => setConfirmingId(skill.id)}
                                className="text-red-600 text-sm hover:underline"
                            >
                                Delete
                            </button>
                        )}
                    </li>
                ))}
                </ul>
        </div>
    )
}

export default Skills