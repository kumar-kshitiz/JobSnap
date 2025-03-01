import { useState } from "react";
import { motion } from "framer-motion";
import "../styles/css/features.css";
import { useNavigate } from "react-router-dom";
import { ClipboardList, Search, Briefcase, Users, Calendar, BarChart2, Edit, Chrome } from "lucide-react";

const All_features = () => {
  const navigate = useNavigate();
  return (
    <div className="relative">
      <div className="absolute left-0 mt-2 w-96 bg-white shadow-lg rounded-lg p-4 grid grid-cols-2 gap-4">
        <div>
          <h3 className="text-gray-500 font-semibold mb-2">Better resumes & cover letters</h3>
          <ul className="space-y-2">
            {[
              { icon: ClipboardList, text: "AI Resume Builder", path: "/ai-resume" },
              { icon: Search, text: "Resume Checker" },
              { icon: Edit, text: "AI Cover Letters" },
              { icon: ClipboardList, text: "Resume Summary Generator" },
              { icon: ClipboardList, text: "Resume Bullet Generator" },
              { icon: ClipboardList, text: "Resume Skills Generator" },
            ].map((item, index) => (
              <motion.li
                key={index}
                className="flex items-center cursor-pointer"
                whileHover={{ scale: 1.05, x: 5 }}
                transition={{ type: "spring", stiffness: 300 }}
                onClick={() => navigate(item.path)}
              >
                <item.icon className="w-4 h-4 mr-2" /> {item.text}
              </motion.li>
            ))}
          </ul>

          <h3 className="text-gray-500 font-semibold mt-4 mb-2">Tailor your resume to jobs</h3>
          <ul className="space-y-2">
            {[
              { icon: Briefcase, text: "Job Tailored Resumes" },
              { icon: Search, text: "Resume Keyword Scanner" },
              { icon: Search, text: "Job Keyword Finder" },
              { icon: Search, text: "Targeted Resume" },
            ].map((item, index) => (
              <motion.li
                key={index}
                className="flex items-center cursor-pointer"
                whileHover={{ scale: 1.05, x: 5 }}
                transition={{ type: "spring", stiffness: 300 }}
              >
                <item.icon className="w-4 h-4 mr-2" /> {item.text}
              </motion.li>
            ))}
          </ul>
        </div>

        <div>
          <h3 className="text-gray-500 font-semibold mb-2">Organize your search</h3>
          <ul className="space-y-2">
            {[
              { icon: Briefcase, text: "Job Tracker" },
              { icon: Users, text: "Contact Tracker" },
              { icon: Calendar, text: "Interview Tracker" },
              { icon: BarChart2, text: "Job Search Metrics" },
            ].map((item, index) => (
              <motion.li
                key={index}
                className="flex items-center cursor-pointer"
                whileHover={{ scale: 1.05, x: 5 }}
                transition={{ type: "spring", stiffness: 300 }}
              >
                <item.icon className="w-4 h-4 mr-2" /> {item.text}
              </motion.li>
            ))}
          </ul>

          <h3 className="text-gray-500 font-semibold mt-4 mb-2">Speed up your search</h3>
          <ul className="space-y-2">
            {[
              { icon: Edit, text: "Job Application Autofill" },
              { icon: Chrome, text: "Chrome Extension" },
            ].map((item, index) => (
              <motion.li
                key={index}
                className="flex items-center cursor-pointer"
                whileHover={{ scale: 1.05, x: 5 }}
                transition={{ type: "spring", stiffness: 300 }}
              >
                <item.icon className="w-4 h-4 mr-2" /> {item.text}
              </motion.li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  );
};

export default All_features;
